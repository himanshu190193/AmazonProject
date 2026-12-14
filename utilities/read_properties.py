import configparser

config = configparser.RawConfigParser()
config.read(".\\configurations\\config.ini")

class Read_Config():
    @staticmethod
    def get_url():
        url = config.get("amazon login info","url")
        return url

    @staticmethod
    def get_username():
        username = config.get("amazon login info","username")
        return username

    @staticmethod
    def get_password():
        password = config.get("amazon login info","password")
        return password


