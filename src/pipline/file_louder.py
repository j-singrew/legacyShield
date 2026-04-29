from config import  logConfig,exception

log_message = logConfig.log_message
CustomException = exception.MyCustomException

def load_file(file_path):
    with open(file_path,"r") as f:
        return f.read()


