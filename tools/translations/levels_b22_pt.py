"""Traducoes do nivel 22 (entrada e saida) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 22: meta ----
    "Input & Output": "Entrada e Saída",
    "Reading and writing data is the first skill every judge expects: tokens or lines, a count or EOF, and output formatted so a column of values lines up.":
        "Ler e escrever dados é a primeira competência que qualquer juiz espera: tokens ou linhas, uma contagem ou EOF, e saída formatada para uma coluna de valores ficar alinhada.",
    "Sum of a line": "Soma de uma Linha",
    "Read N on the first line, then N whole numbers on the next line. Print their sum. This is the shape of most beginner input: a count, then one record line.":
        "Lê N na primeira linha e depois N números inteiros na linha seguinte. Imprime a soma. É a forma da maioria das entradas de principiante: uma contagem e depois uma linha de registos.",
    "Read N first, then loop N times": "Lê N primeiro e depois repete N vezes",
    "Keep a running total instead of storing the values":
        "Guarda um total corrente em vez de armazenar os valores",
    "Print the total once, after the loop": "Imprime o total uma vez, depois do ciclo",
    "Read until EOF": "Ler até ao EOF",
    "Read whole numbers until the input ends and print their sum. No count is given: the loop ends when there is nothing left to read.":
        "Lê números inteiros até a entrada acabar e imprime a soma. Não há contagem: o ciclo termina quando não há mais nada para ler.",
    "Keep reading while another token exists": "Continua a ler enquanto existir outro token",
    "Add each value as it arrives, no count needed":
        "Soma cada valor à chegada, sem precisar de contagem",
    "Print the total once the input is exhausted":
        "Imprime o total quando a entrada se esgotar",
    "Fixed-width table": "Tabela de Largura Fixa",
    "Read N, then N records of a name and a whole number. Print each record with the name left-justified in 10 columns, a vertical bar, and the number right-justified in 5 columns.":
        "Lê N e depois N registos com um nome e um número inteiro. Imprime cada registo com o nome alinhado à esquerda em 10 colunas, uma barra vertical e o número alinhado à direita em 5 colunas.",
    "Read N and loop N times, one record per line":
        "Lê N e repete N vezes, um registo por linha",
    "Pad the name with spaces on the right up to 10 columns":
        "Preenche o nome com espaços à direita até 10 colunas",
    "Pad the number with spaces on the left up to 5 columns":
        "Preenche o número com espaços à esquerda até 5 colunas",

    # ---- conceitos ----
    "What does standard input mean for a program?":
        "O que significa a entrada padrão para um programa?",
    "The stream of data the program can read while it runs":
        "O fluxo de dados que o programa pode ler enquanto corre",
    "A file the program must open before reading":
        "Um ficheiro que o programa tem de abrir antes de ler",
    "Text the user typed before the program started":
        "Texto que o utilizador escreveu antes de o programa arrancar",
    "The arguments passed on the command line":
        "Os argumentos passados na linha de comandos",
    "The program pulls from it as it goes, which is why a judge can feed it through a pipe.":
        "O programa vai puxando dela, e é por isso que um juiz lhe pode alimentar dados por um pipe.",
    "What separates tokens when input is read token by token?":
        "O que separa os tokens quando a entrada é lida token a token?",
    "Exactly one space": "Exatamente um espaço",
    "Any run of whitespace": "Qualquer sequência de espaços em branco",
    "A newline only": "Só uma mudança de linha",
    "Spaces, tabs and newlines all act as separators, so the visual layout of the input rarely matters.":
        "Espaços, tabulações e mudanças de linha servem todos de separador, por isso a disposição visual da entrada raramente importa.",
    "What does reading a whole line return that reading tokens does not?":
        "O que devolve ler uma linha inteira que ler tokens não devolve?",
    "Only the first word of the line": "Só a primeira palavra da linha",
    "The position of the line in the file": "A posição da linha no ficheiro",
    "The spaces inside the line": "Os espaços dentro da linha",
    "Nothing, both reads behave the same": "Nada, as duas leituras comportam-se igual",
    "A line read keeps everything up to the newline, including the blanks that separate the words.":
        "Ler uma linha guarda tudo até à mudança de linha, incluindo os espaços que separam as palavras.",
    "What is EOF?": "O que é o EOF?",
    "A special character the user types last": "Um caractere especial que o utilizador escreve no fim",
    "An error the reader raises on bad input": "Um erro que o leitor lança em entrada inválida",
    "The end of the first line": "O fim da primeira linha",
    "The marker that the input has no more data": "O marcador de que a entrada não tem mais dados",
    "Reads past the end return this marker, which is how a loop stops when no count was given.":
        "As leituras depois do fim devolvem este marcador, e é assim que um ciclo pára quando não houve contagem.",
    "Why do many exercises put a count on the first line?":
        "Porque é que muitos exercícios põem uma contagem na primeira linha?",
    "So the program knows how many items follow without relying on EOF":
        "Para o programa saber quantos itens vêm a seguir sem depender do EOF",
    "Because the first line is ignored anyway": "Porque a primeira linha é ignorada de qualquer modo",
    "To make the input file longer": "Para tornar o ficheiro de entrada mais longo",
    "Because tokens cannot be counted": "Porque os tokens não podem ser contados",
    "The count turns an open-ended read into a bounded loop, which is easier to get right.":
        "A contagem transforma uma leitura aberta num ciclo limitado, que é mais fácil de acertar.",
    "What is parsing?": "O que é conversão (parsing)?",
    "Printing a value as text": "Imprimir um valor como texto",
    "Turning text into a value the program can compute with":
        "Transformar texto num valor com que o programa possa calcular",
    "Sorting the input records": "Ordenar os registos de entrada",
    "Splitting text on every space": "Dividir o texto em todos os espaços",
    "The text '42' only becomes the number 42 after a conversion step runs.":
        "O texto '42' só passa a ser o número 42 depois de correr um passo de conversão.",
    "What does a parsing failure usually mean?":
        "O que significa normalmente uma falha de conversão?",
    "The program ran out of memory": "O programa ficou sem memória",
    "The input was completely empty": "A entrada estava completamente vazia",
    "The text did not have the shape the parser expected":
        "O texto não tinha a forma que o conversor esperava",
    "The output buffer was full": "O buffer de saída estava cheio",
    "A parser walks the characters one by one and reports the spot where the shape broke.":
        "Um conversor percorre os caracteres um a um e indica o ponto onde a forma se quebrou.",
    "What happens when text like '12abc' is converted to a whole number?":
        "O que acontece quando texto como '12abc' é convertido num número inteiro?",
    "It returns 12 and ignores the rest": "Devolve 12 e ignora o resto",
    "It loops forever looking for more digits": "Repete para sempre à procura de mais dígitos",
    "It fails, because the whole text is not a number":
        "Falha, porque o texto todo não é um número",
    "Conversion expects every character to belong to the number, so the trailing letters make the text invalid.":
        "A conversão espera que cada caractere pertença ao número, por isso as letras no fim tornam o texto inválido.",
    "Why should parsed values be checked before use?":
        "Porque é que os valores convertidos devem ser verificados antes de usar?",
    "A bad conversion can crash or silently produce a wrong value":
        "Uma conversão errada pode rebentar ou produzir um valor errado em silêncio",
    "Numbers are always valid": "Os números são sempre válidos",
    "The compiler rejects bad input before it runs": "O compilador rejeita entrada inválida antes de correr",
    "The operating system filters the input": "O sistema operativo filtra a entrada",
    "Input comes from outside the program, so nothing about its shape can be taken for granted.":
        "A entrada vem de fora do programa, por isso nada sobre a sua forma pode ser dado como certo.",
    "What is the result of splitting 'a  b   c' on whitespace?":
        "Qual é o resultado de dividir 'a  b   c' nos espaços em branco?",
    "Five pieces, three of them empty": "Cinco partes, três delas vazias",
    "Three pieces: a, b and c": "Três partes: a, b e c",
    "One piece with the spaces kept": "Uma parte com os espaços mantidos",
    "Two pieces, a and b c": "Duas partes, a e b c",
    "A run of whitespace collapses into a single separator, so no empty pieces appear between words.":
        "Uma sequência de espaços em branco colapsa num só separador, por isso não aparecem partes vazias entre palavras.",
    "What does trimming text before parsing protect against?":
        "Contra o que protege aparar o texto antes de converter?",
    "Duplicate letters in the value": "Letras repetidas no valor",
    "Numbers that are too large to hold": "Números demasiado grandes para guardar",
    "Leading or trailing blanks that are not part of the value":
        "Espaços no início ou no fim que não fazem parte do valor",
    "Input that arrives out of order": "Entrada que chega fora de ordem",
    "A space before or after the value is not part of the number, so it has to be removed first.":
        "Um espaço antes ou depois do valor não faz parte do número, por isso tem de ser removido primeiro.",
    "What does the newline escape sequence mean in output?":
        "O que significa a sequência de escape de mudança de linha na saída?",
    "Print an extra blank line": "Imprimir uma linha em branco a mais",
    "Insert a tab character": "Inserir um caractere de tabulação",
    "End the program": "Terminar o programa",
    "End this line and start the next one": "Terminar esta linha e começar a seguinte",
    "Without it every print lands on the same line and the output becomes impossible to read.":
        "Sem ela todas as impressões caem na mesma linha e a saída fica impossível de ler.",
    "What does printing a number with a fixed number of decimals do?":
        "O que faz imprimir um número com um número fixo de casas decimais?",
    "Shows the same number of digits after the point every time":
        "Mostra sempre o mesmo número de dígitos depois da vírgula",
    "Rounds the value to a whole number": "Arredonda o valor para um inteiro",
    "Adds leading zeros before the point": "Acrescenta zeros à esquerda antes da vírgula",
    "Switches the value to scientific notation": "Passa o valor para notação científica",
    "The format decides how many fractional digits appear, which keeps a column of numbers aligned.":
        "O formato decide quantos dígitos fracionários aparecem, o que mantém uma coluna de números alinhada.",
    "What is padding in formatted output?":
        "O que é preenchimento na saída formatada?",
    "Characters removed from the end of the value": "Caracteres removidos do fim do valor",
    "Spaces added so every field reaches the same width":
        "Espaços acrescentados para cada campo chegar à mesma largura",
    "A border drawn around the output": "Uma moldura desenhada à volta da saída",
    "A leading zero added to every number": "Um zero à esquerda acrescentado a cada número",
    "Padding is what makes a column of values line up, justified left or right as the format asks.":
        "O preenchimento é o que faz uma coluna de valores alinhar, à esquerda ou à direita conforme o formato pede.",
    "Why right-justify numbers in a table?":
        "Porque alinhar os números à direita numa tabela?",
    "Because the numbers are sorted": "Porque os números estão ordenados",
    "To make the output smaller": "Para tornar a saída mais pequena",
    "So digits of the same place value line up": "Para os dígitos do mesmo valor posicional alinharem",
    "Because left-justifying numbers is not allowed": "Porque alinhar números à esquerda não é permitido",
    "The units digit sits at the right edge, which makes magnitudes comparable at a glance.":
        "O dígito das unidades fica na margem direita, o que torna as grandezas comparáveis de relance.",
    "What does right-justifying a shorter value add, and on which side?":
        "O que acrescenta alinhar um valor mais curto à direita, e de que lado?",
    "Spaces, on the right": "Espaços, à direita",
    "Zeros, on the left": "Zeros, à esquerda",
    "Zeros, on the right": "Zeros, à direita",
    "Spaces, on the left": "Espaços, à esquerda",
    "The value is pushed toward the right edge, so the empty space stays in front of it.":
        "O valor é empurrado para a margem direita, por isso o espaço vazio fica à frente dele.",
    "What is buffered output?":
        "O que é saída em buffer?",
    "Text collected in memory before it is written to the destination":
        "Texto juntado em memória antes de ser escrito no destino",
    "Text encrypted before it is printed": "Texto cifrado antes de ser impresso",
    "Text printed twice for safety": "Texto impresso duas vezes por segurança",
    "Text sorted before it is printed": "Texto ordenado antes de ser impresso",
    "Buffering avoids one write per line, but it also means text can sit unseen until the buffer flushes.":
        "O buffer evita uma escrita por linha, mas também significa que o texto pode ficar invisível até o buffer esvaziar.",
    "Why can a program's output appear only at the very end?":
        "Porque é que a saída de um programa pode aparecer só no fim?",
    "The output is written to a temporary file": "A saída é escrita num ficheiro temporário",
    "The buffer is flushed when it fills or when the program exits":
        "O buffer esvazia quando enche ou quando o programa termina",
    "The judge only reads after the program ends": "O juiz só lê depois de o programa terminar",
    "Printing is queued by the processor": "A impressão é enfileirada pelo processador",
    "Nothing is lost; the text simply waits in the buffer until the runtime decides to write it.":
        "Nada se perde; o texto apenas espera no buffer até o runtime decidir escrevê-lo.",
    "What is the classic mistake when mixing line reads with token reads?":
        "Qual é o erro clássico ao misturar leituras de linha com leituras de token?",
    "Tokens and lines cannot be mixed at all": "Tokens e linhas não podem ser misturados de todo",
    "The line read returns the count instead": "A leitura de linha devolve a contagem",
    "The newline left by a token read is eaten by the next line read":
        "A mudança de linha deixada por uma leitura de token é comida pela leitura de linha seguinte",
    "The read buffer grows without bound": "O buffer de leitura cresce sem limite",
    "A token read stops before the newline, so the following line read sees an empty leftover line.":
        "Uma leitura de token pára antes da mudança de linha, por isso a leitura de linha seguinte vê uma linha vazia.",
    "What is a delimiter?": "O que é um delimitador?",
    "The first field of the input": "O primeiro campo da entrada",
    "The last character of the file": "O último caractere do ficheiro",
    "A marker that ends the output": "Um marcador que termina a saída",
    "The text that separates fields in the input": "O texto que separa os campos na entrada",
    "Commas, tabs and spaces are delimiters; knowing the delimiter is the first step of any parser.":
        "Vírgulas, tabulações e espaços são delimitadores; saber o delimitador é o primeiro passo de qualquer conversor.",
    "What does CSV stand for?": "O que significa CSV?",
    "Comma-separated values": "Valores separados por vírgulas",
    "Character-stream verification": "Verificação de fluxo de caracteres",
    "Computed string values": "Valores de texto calculados",
    "Column-separated variables": "Variáveis separadas por colunas",
    "Each line holds one record and the commas split that record into its fields.":
        "Cada linha tem um registo e as vírgulas dividem esse registo nos seus campos.",
    "Why can a comma inside a CSV field break a naive parser?":
        "Porque é que uma vírgula dentro de um campo CSV pode quebrar um conversor ingénuo?",
    "Commas are always removed from fields": "As vírgulas são sempre removidas dos campos",
    "The parser cannot tell a separator from part of the value":
        "O conversor não distingue um separador de parte do valor",
    "The field is silently skipped": "O campo é saltado em silêncio",
    "CSV forbids commas inside fields": "O CSV proíbe vírgulas dentro dos campos",
    "Quoting marks which commas are data, which is why CSV readers understand quotes.":
        "As aspas marcam que vírgulas são dados, e é por isso que os leitores de CSV entendem aspas.",
    "What is the usual shape of line-oriented input?":
        "Qual é a forma habitual de entrada orientada a linhas?",
    "One record spread across many files": "Um registo espalhado por muitos ficheiros",
    "Records in random order ending with a sentinel word":
        "Registos em ordem aleatória terminados por uma palavra sentinela",
    "A count on the first line, then one record per line":
        "Uma contagem na primeira linha e depois um registo por linha",
    "Binary blocks of a fixed size": "Blocos binários de tamanho fixo",
    "Reading the count first and looping that many times is the pattern most exercises rely on.":
        "Ler a contagem primeiro e repetir esse número de vezes é o padrão em que a maioria dos exercícios se apoia.",
    "What is a sentinel value in a read loop?":
        "O que é um valor sentinela num ciclo de leitura?",
    "The largest value in the input": "O maior valor da entrada",
    "The first value of the input": "O primeiro valor da entrada",
    "A value chosen at random by the reader": "Um valor escolhido ao acaso pelo leitor",
    "A special value that marks the end of the data":
        "Um valor especial que marca o fim dos dados",
    "Instead of counting records, the loop stops as soon as the sentinel appears.":
        "Em vez de contar registos, o ciclo pára assim que a sentinela aparece.",
    "What do reading a file and reading standard input have in common?":
        "O que têm em comum ler um ficheiro e ler a entrada padrão?",
    "The same reads work on both, line or token at a time":
        "As mesmas leituras servem nos dois, linha ou token de cada vez",
    "Nothing, they need completely different code": "Nada, precisam de código completamente diferente",
    "Files need a password to open": "Os ficheiros precisam de palavra-passe para abrir",
    "Standard input cannot be buffered": "A entrada padrão não pode ter buffer",
    "Both are streams: the program pulls bytes through the same interface either way.":
        "Ambos são fluxos: o programa puxa bytes pela mesma interface de qualquer forma.",
    "What is a stream?": "O que é um fluxo (stream)?",
    "A fixed-size array held in memory": "Um array de tamanho fixo em memória",
    "A sequence of values read or written in order": "Uma sequência de valores lidos ou escritos por ordem",
    "A background thread": "Uma thread em segundo plano",
    "A kind of loop": "Um tipo de ciclo",
    "The program does not know the length in advance; it just asks for the next piece.":
        "O programa não sabe o comprimento de antemão; só pede a peça seguinte.",
    "Why is building output in a buffer before printing often faster?":
        "Porque é que juntar a saída num buffer antes de imprimir é muitas vezes mais rápido?",
    "It compresses the text": "Comprime o texto",
    "It sorts the lines alphabetically": "Ordena as linhas alfabeticamente",
    "It avoids a separate write for every piece of output":
        "Evita uma escrita separada por cada pedaço de saída",
    "It removes duplicate lines": "Remove as linhas repetidas",
    "One write of a large text costs far less than many small writes, which matters inside a tight loop.":
        "Uma escrita de um texto grande custa muito menos do que muitas pequenas, o que importa dentro de um ciclo apertado.",
    "What is the risk of reading the whole input with no limit on its size?":
        "Qual é o risco de ler a entrada toda sem limite de tamanho?",
    "The program reads only the first line": "O programa lê só a primeira linha",
    "The operating system truncates the file": "O sistema operativo corta o ficheiro",
    "The parser stops at the first error": "O conversor pára no primeiro erro",
    "A huge or endless input exhausts memory": "Uma entrada enorme ou sem fim esgota a memória",
    "Reading everything at once is convenient, but the whole input has to fit in memory.":
        "Ler tudo de uma vez é prático, mas a entrada toda tem de caber na memória.",
    "What does the position in a parse error message usually point at?":
        "Para onde aponta normalmente a posição numa mensagem de erro de conversão?",
    "Where the text stopped matching the expected shape":
        "Para onde o texto deixou de corresponder à forma esperada",
    "The line where the program started": "Para a linha onde o programa começou",
    "The end of the file": "Para o fim do ficheiro",
    "The first character of the input": "Para o primeiro caractere da entrada",
    "The message counts characters or lines consumed, so the offending spot is where the counting stopped.":
        "A mensagem conta caracteres ou linhas consumidos, por isso o ponto culpado é onde a contagem parou.",
    "What is the first step of processing any formatted input?":
        "Qual é o primeiro passo de processar qualquer entrada formatada?",
    "Convert every token to a number": "Converter cada token num número",
    "Decide what the fields are and what separates them":
        "Decidir quais são os campos e o que os separa",
    "Sort the input lines": "Ordenar as linhas de entrada",
    "Count the total characters": "Contar os caracteres totais",
    "Once the fields and the delimiter are known, parsing becomes a mechanical step.":
        "Depois de se conhecerem os campos e o delimitador, a conversão passa a ser um passo mecânico.",
}
