from config import  logConfig,exception


log_message = logConfig.log_message
CustomException = exception.MyCustomException

def parse_cobol(code):
    lines = code.split("\n")

    return {
        "raw_lines": lines,
        "statements": [line.strip() for line in lines if line.strip()]
    }