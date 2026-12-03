import os 
import logfire

logfire.configure()

def parse_log_error():
    with logfire.span("Checking dbt logs") as span:
        try :
            with open("./logs/dbt.log", "r") as f:
                lines_error = ''
                for line in f.readlines():
                    if line.__contains__('[error]'):                        
                        lines_error+=line+'\n'
                    f.close()

            if len(lines_error)>0:
                raise ValueError(f'An error happened while running dbt models : {lines_error}')
                
            logfire.info("Logs successfully read, no error happened", attributes={"status":"error"})
            span.set_attribute("status", "success")
            os.remove("./logs/dbt.log")

        except ValueError as e:
            logfire.error(str(e), attributes={"status":"error"})
            span.set_attribute("status", "error")
            os.remove("./logs/dbt.log")

        except FileNotFoundError as e:
            logfire.warning("No dbt log file found")
            span.set_attribute("status", "success")

parse_log_error()