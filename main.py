from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import mysql.connector
from models import LifeEvent, Event, Artist


#establish connection
def get_connection():
    return mysql.connector.connect(
            host="localhost",
            user="zimmerl",
            password="2112",
            database="db_microservice"
        )
        

#class definitions
class LifeEvent(BaseModel):
    life_id: Optional[int] = None
    title: str
    date: Optional[str] = None
    time: Optional[str] = None
    time_till: Optional[str] = None
    color: int

app = FastAPI()

# GET REQUESTS

@app.get("/")              #when the root is visited it calls read root
def read_root():
    return {"message": "API up and running"}


@app.get("/lives")
def get_all_lives():
    try:
        # Connect to database
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        
        # Get all lives
        cursor.execute("SELECT * FROM lives")
        results = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        return {"count": len(results), "data": results}
    
    except Exception:
        return {"error with getting lives"}
    


# POST REQUESTS

@app.post("/lives")
def create_life_event(event: LifeEvent):
    try:
        connection = get_connection()
        
        cursor = connection.cursor()
        
        # INSERT new data
        cursor.execute("INSERT INTO lives (title, date, time, time_till, color)VALUES (%s, %s, %s, %s, %s)",
                      (event.title, event.date, event.time, event.time_till, event.color))
        
        # Save the changes
        connection.commit()
        
        cursor.close()
        connection.close()
        
        return {"message": "Life event created!"}

    except Exception:
        return {"error with creating new life"}
    


# DELETE REQUESTS
@app.delete("/lives/{life_id}")
def delete_life_event(life_id: int):
    try:
        connection = get_connection()
        
        cursor = connection.cursor()
        
        # Delete the life event
        cursor.execute("DELETE FROM lives WHERE life_id = %s", (life_id,))
        
        # Check if anything was deleted
        if cursor.rowcount == 0:
            connection.close()
            return {"error": "Life event not found"}
        
        connection.commit()
        cursor.close()
        connection.close()
        
        return {"message": "Life event deleted successfully!"}
    
    except Exception:
        return {"error"}


# ==================== ARTISTS ====================

@app.get("/artists")
def get_all_artists():
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM artists")
        results = cursor.fetchall()
        cursor.close()
        connection.close()
        return {"count": len(results), "data": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting artists: {str(e)}")

@app.get("/artists/{artist_id}")
def get_artist(artist_id: int):
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM artists WHERE artist_id = %s", (artist_id,))
        result = cursor.fetchone()
        if not result:
            raise HTTPException(status_code=404, detail="Artist not found")
        cursor.close()
        connection.close()
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting artist: {str(e)}")

@app.post("/artists")
def create_artist(artist: Artist):
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO artists (name) VALUES (%s)",
            (artist.name,)
        )
        connection.commit()
        cursor.close()
        connection.close()
        return {"message": "Artist created!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating artist: {str(e)}")

@app.delete("/artists/{artist_id}")
def delete_artist(artist_id: int):
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("DELETE FROM artists WHERE artist_id = %s", (artist_id,))
        if cursor.rowcount == 0:
            connection.close()
            raise HTTPException(status_code=404, detail="Artist not found")
        connection.commit()
        cursor.close()
        connection.close()
        return {"message": "Artist deleted successfully!"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting artist: {str(e)}")


# ==================== EVENTS ====================

@app.get("/events")
def get_all_events():
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM events")
        results = cursor.fetchall()
        cursor.close()
        connection.close()
        return {"count": len(results), "data": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting events: {str(e)}")

@app.post("/events")
def create_event(event: Event):
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO events (title, time, location) VALUES (%s, %s, %s)",
            (event.title, event.time, event.location)
        )
        connection.commit()
        cursor.close()
        connection.close()
        return {"message": "Event created!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating event: {str(e)}")

@app.delete("/events/{event_id}")
def delete_event(event_id: int):
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("DELETE FROM events WHERE event_id = %s", (event_id,))
        if cursor.rowcount == 0:
            connection.close()
            raise HTTPException(status_code=404, detail="Event not found")
        connection.commit()
        cursor.close()
        connection.close()
        return {"message": "Event deleted successfully!"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting event: {str(e)}")