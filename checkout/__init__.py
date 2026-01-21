from database import get_db

def checkout_logic():
    db = get_db()
    db.row_factory = None  

    events = db.execute("SELECT fee FROM events").fetchall()
#uncomment this line initially for the crash screenshot
#    1 / 0

    total = 0
    for e in events:
        fee = e[0]
        total = 0
        for e in events:
            total += e[0]
            
    return total
