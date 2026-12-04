using System.Diagnostics;
using System.Runtime.InteropServices;

namespace CodeQuest.Services;

/// <summary>
/// Jails a child process (and everything it spawns) in a Windows Job Object with
/// hard limits: memory, CPU time and process count. KILL_ON_JOB_CLOSE guarantees
/// no orphan processes survive once the job handle is released, and Terminate()
/// kills the whole tree in one call - far more reliable than killing a PID.
///
/// Used by LocalCodeRunner around user submissions. If the OS refuses the job
/// (non-Windows, or a restrictive parent job), the caller falls back to the
/// previous timeout + process-tree kill behaviour.
/// </summary>
internal sealed class ProcessSandbox : IDisposable
{
    private const ulong ProcessMemoryLimitBytes = 512UL * 1024 * 1024;   // 512 MB per process
    private const ulong JobMemoryLimitBytes = 1024UL * 1024 * 1024;      // 1 GB across the tree
    private const long CpuTimeLimit = 30_000_0000;                       // 30 s CPU (100 ns units)
    private const uint ActiveProcessLimit = 32;

    private const uint JOB_OBJECT_LIMIT_PROCESS_TIME = 0x00000002;
    private const uint JOB_OBJECT_LIMIT_ACTIVE_PROCESS = 0x00000008;
    private const uint JOB_OBJECT_LIMIT_PROCESS_MEMORY = 0x00000100;
    private const uint JOB_OBJECT_LIMIT_JOB_MEMORY = 0x00000200;
    private const uint JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE = 0x00002000;

    private const int JobObjectExtendedLimitInformation = 9;

    private IntPtr _handle;

    private ProcessSandbox(IntPtr handle) => _handle = handle;

    /// <summary>Creates a job and assigns the (already started) process to it. Null on failure.</summary>
    public static ProcessSandbox? TryCreate(Process process)
    {
        if (!OperatingSystem.IsWindows())
            return null;

        IntPtr job = IntPtr.Zero;
        bool assigned = false;
        try
        {
            job = CreateJobObject(IntPtr.Zero, null);
            if (job == IntPtr.Zero)
                return null;

            var info = new JOBOBJECT_EXTENDED_LIMIT_INFORMATION();
            info.BasicLimitInformation.LimitFlags =
                JOB_OBJECT_LIMIT_PROCESS_TIME |
                JOB_OBJECT_LIMIT_ACTIVE_PROCESS |
                JOB_OBJECT_LIMIT_PROCESS_MEMORY |
                JOB_OBJECT_LIMIT_JOB_MEMORY |
                JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE;
            info.BasicLimitInformation.PerProcessUserTimeLimit = CpuTimeLimit;
            info.BasicLimitInformation.ActiveProcessLimit = ActiveProcessLimit;
            info.ProcessMemoryLimit = (UIntPtr)ProcessMemoryLimitBytes;
            info.JobMemoryLimit = (UIntPtr)JobMemoryLimitBytes;

            int size = Marshal.SizeOf<JOBOBJECT_EXTENDED_LIMIT_INFORMATION>();
            IntPtr buffer = Marshal.AllocHGlobal(size);
            try
            {
                Marshal.StructureToPtr(info, buffer, fDeleteOld: false);
                if (!SetInformationJobObject(job, JobObjectExtendedLimitInformation, buffer, (uint)size))
                    return null;
            }
            finally
            {
                Marshal.FreeHGlobal(buffer);
            }

            if (!AssignProcessToJobObject(job, process.Handle))
                return null;

            assigned = true;
            return new ProcessSandbox(job);
        }
        catch
        {
            return null;
        }
        finally
        {
            // Release the job only when the process was never assigned: with
            // KILL_ON_JOB_CLOSE set, closing an assigned job would kill the process.
            if (job != IntPtr.Zero && !assigned)
                CloseHandle(job);
        }
    }

    /// <summary>Kills every process in the job immediately.</summary>
    public void Terminate()
    {
        if (_handle != IntPtr.Zero)
            TerminateJobObject(_handle, 1);
    }

    public void Dispose()
    {
        if (_handle != IntPtr.Zero)
        {
            CloseHandle(_handle); // KILL_ON_JOB_CLOSE also cleans up stragglers
            _handle = IntPtr.Zero;
        }
    }

    [DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
    private static extern IntPtr CreateJobObject(IntPtr lpJobAttributes, string? lpName);

    [DllImport("kernel32.dll", SetLastError = true)]
    private static extern bool SetInformationJobObject(IntPtr hJob, int jobObjectInfoClass, IntPtr lpJobObjectInfo, uint cbJobObjectInfoLength);

    [DllImport("kernel32.dll", SetLastError = true)]
    private static extern bool AssignProcessToJobObject(IntPtr hJob, IntPtr hProcess);

    [DllImport("kernel32.dll", SetLastError = true)]
    private static extern bool TerminateJobObject(IntPtr hJob, uint uExitCode);

    [DllImport("kernel32.dll", SetLastError = true)]
    private static extern bool CloseHandle(IntPtr hObject);

    [StructLayout(LayoutKind.Sequential)]
    private struct JOBOBJECT_BASIC_LIMIT_INFORMATION
    {
        public long PerProcessUserTimeLimit;
        public long PerJobUserTimeLimit;
        public uint LimitFlags;
        public UIntPtr MinimumWorkingSetSize;
        public UIntPtr MaximumWorkingSetSize;
        public uint ActiveProcessLimit;
        public UIntPtr Affinity;
        public uint PriorityClass;
        public uint SchedulingClass;
    }

    [StructLayout(LayoutKind.Sequential)]
    private struct IO_COUNTERS
    {
        public ulong ReadOperationCount;
        public ulong WriteOperationCount;
        public ulong OtherOperationCount;
        public ulong ReadTransferCount;
        public ulong WriteTransferCount;
        public ulong OtherTransferCount;
    }

    [StructLayout(LayoutKind.Sequential)]
    private struct JOBOBJECT_EXTENDED_LIMIT_INFORMATION
    {
        public JOBOBJECT_BASIC_LIMIT_INFORMATION BasicLimitInformation;
        public IO_COUNTERS IoInfo;
        public UIntPtr ProcessMemoryLimit;
        public UIntPtr JobMemoryLimit;
        public UIntPtr PeakProcessMemoryUsed;
        public UIntPtr PeakJobMemoryUsed;
    }
}