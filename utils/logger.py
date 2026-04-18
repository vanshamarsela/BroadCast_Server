import logging
from colorama import init, Fore, Style

# Initialize colorama for Windows support
init(autoreset=True)

class ColoredFormatter(logging.Formatter):
    """Custom formatter to add colors to log messages based on their level."""
    
    COLORS = {
        'DEBUG': Fore.CYAN,
        'INFO': Fore.GREEN,
        'WARNING': Fore.YELLOW,
        'ERROR': Fore.RED,
        'CRITICAL': Fore.RED + Style.BRIGHT,
    }

    def format(self, record):
        log_color = self.COLORS.get(record.levelname, '')
        format_str = f"{Fore.LIGHTBLACK_EX}%(asctime)s{Style.RESET_ALL} - {log_color}%(levelname)s{Style.RESET_ALL} - %(message)s"
        formatter = logging.Formatter(format_str, datefmt="%Y-%m-%d %H:%M:%S")
        return formatter.format(record)

def get_logger(name):
    """Returns a colored logger instance."""
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(ColoredFormatter())
        logger.addHandler(console_handler)
        
    return logger
