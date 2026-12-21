from database import Database
from manager import Manager
from config import DB_CONFIG

class Log:
    def __init__(self, db_config):
        self.db = Database(db_config)
        
        