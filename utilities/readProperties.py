import configparser
import os

config = configparser.RawConfigParser()
config.read(os.path.abspath(os.curdir)+'\\configurations\\config.ini')

class ReadConfig:
    @staticmethod
    def getApplicationUrl():
        url=(config.get('commonInfo','baseUrl'))
        return url

    @staticmethod
    def getFirstName():
        firstname=(config.get('commonInfo','FirstName'))
        return firstname

    @staticmethod
    def getLastName():
        lastname=(config.get('commonInfo','LastName'))
        return lastname

    @staticmethod
    def getCountry():
        country = (config.get('commonInfo', 'Country'))
        return country

    @staticmethod
    def getEmail():
        email = (config.get('commonInfo', 'Email'))
        return email

    @staticmethod
    def getPassword():
        password=(config.get('commonInfo', 'Password'))
        return password

    @staticmethod
    def getPin():
        pin = (config.get('commonInfo', 'Pin'))
        return pin