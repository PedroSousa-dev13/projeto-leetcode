using Xunit;

// Tests mutate process-wide environment variables (CODEQUEST_DATA_DIR, PATH),
// so they must not run in parallel.
[assembly: CollectionBehavior(DisableTestParallelization = true)]