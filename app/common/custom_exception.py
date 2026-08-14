import sys

class CustomException(Exception):
    def __init__(self,message:str,get_detailed:Exception=None):
        self.error_message = self.get_detailed_error(message,get_detailed)
        super().__init__(self.error_message)

    @staticmethod
    def get_detailed_error(message,get_detailed):
        _,_, tb = sys.exc_info()
        file_name = tb.tb_frame.f_code.co_filename if tb else "Unknown file"
        line_number = tb.tb_lineno if tb else "Unknown line no"

        return(
            f"{message} | Error: {get_detailed}"
            f"file: {file_name} | {line_number}"
        ) 
    def __str__(self):
        return super().__str__()