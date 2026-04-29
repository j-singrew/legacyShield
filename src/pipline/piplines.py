from config import  logConfig,exception

from src.pipline import file_louder,report
log_message = logConfig.log_message
CustomException = exception.MyCustomException
def Cobolpipline(file_path):

    raw_code = file_louder.load_file(file_path)
    cobol_report =  report.reports(raw_code )

    return cobol_report


