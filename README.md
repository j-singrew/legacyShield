# legacyShield
legacy Software - Protection ,Audit software

insurers, and government departments collectively run thousands of COBOL and legacy mainframe systems that have never been subjected to a modern security audit. These systems process every pension payment, every tax collection, every mortgage, and every insurance claim in the country. Not one of them can be scanned by any commercially available security tool. LegacyShield is the first AI system purpose-built to change that.


The Practical Scoping Decision
For your MVP parser, target IBM Enterprise COBOL on z/OS as your primary dialect. That covers your most valuable clients — the South African Big Four banks — and gives you a clearly scoped problem rather than an open-ended one.
Document explicitly in your code and your README that version one of the parser targets IBM Enterprise COBOL. Other dialects are on the roadmap. This is not a limitation — it is appropriate scope management. No enterprise client expects a week-six product to handle every edge case. They expect it to handle their specific environment reliably.
The Specific Parsing Challenges Worth Knowing

A few things will trip up a naive parser regardless of COBOL version.
The fixed-format column structure is the first one. Traditional COBOL is not free-form text. Columns 1 to 6 are sequence numbers, column 7 is the indicator area — an asterisk means a comment line, a hyphen means line continuation — and columns 8 to 11 are the A margin where division and section headers and paragraph names must start. Columns 12 to 72 are the B margin where statements live. Column 73 onwards is ignored. A parser that does not respect this column structure will misidentify comments as code and miss paragraph boundaries.
COPY statements are the second challenge. COBOL programs frequently include copybooks — external files pulled in at compile time with the COPY statement. Your parser will encounter COPY statements that reference files not present in the code you are analysing. You need to handle these gracefully — log that a copybook was referenced, continue parsing, do not crash.
The EXEC SQL block is the third. SQL embedded in COBOL sits between EXEC SQL and END-EXEC markers. The content between those markers is not COBOL — it is SQL. Your parser needs to recognise this boundary and treat the block as a single unit rather than trying to parse the SQL as COBOL syntax.
Continuation lines are the fourth. A COBOL statement can span multiple lines using the hyphen indicator in column 7. A naive line-by-line parser will split these incorrectly.
The Approach That Works
Build your parser in layers rather than trying to handle everything at once.
Layer one handles the column structure — strips sequence numbers, identifies comment lines, identifies continuation lines and joins them, identifies the indicator column. This pre-processing step normalises the raw COBOL text before any structural parsing happens.
Layer two identifies division and section boundaries — finds IDENTIFICATION DIVISION, ENVIRONMENT DIVISION, DATA DIVISION, and PROCEDURE DIVISION markers. Everything before PROCEDURE DIVISION is metadata. Your chunking logic only needs to operate on PROCEDURE DIVISION content.
Layer three identifies paragraph boundaries within the PROCEDURE DIVISION — finds names in the A margin followed by a period, uses these as chunk delimiters. Each paragraph becomes one chunk with its name, start line, and end line recorded as metadata.
Layer four handles special blocks — identifies EXEC SQL blocks and COPY statements, flags them in the chunk metadata rather than trying to parse their contents.
Build and test each layer independently before connecting them. Your unit tests for the parser are the most important tests in your entire codebase — if the parser produces wrong chunks everything downstream produces wrong results.