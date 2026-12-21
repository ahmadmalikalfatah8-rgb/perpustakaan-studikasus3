from database import Database
from log import Log
from manager import Manager
from config import DB_CONFIG
from app import App

def main():
    db = Database(DB_CONFIG)
    log = Log(DB_CONFIG)
    manager = Manager(db, log)
    app = App(manager)
    
    app.jalankan()
    
if __name__ == "__main__":
    main()