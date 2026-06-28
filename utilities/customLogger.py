import logging
import os


class LogGen:
    @staticmethod
    def loggen():
        base_dir = os.path.dirname(os.path.dirname(__file__))
        path = os.path.join(base_dir, 'logs', 'automation.log')
        logging.basicConfig(
            filename=path,
            format='%(asctime)s: %(levelname)s: %(message)s',
            datefmt='%d/%m/%Y %I:%M:%S %p',
            force=True  # <--- The magic fix!
        )

        logger = logging.getLogger()
        logger.setLevel(logging.DEBUG)
        return logger