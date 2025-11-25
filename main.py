
from fastapi import FastAPI, HTTPException
import pandas as pd
import psycopg2

# create FastAPI object
app = FastAPI()


def getConnection():
    # create connection
    conn = psycopg2.connect(
        dbname="neondb", user="neondb_owner", password="npg_sLfVg8iW4EwO",
        host="ep-steep-water-a102fmjl-pooler.ap-southeast-1.aws.neon.tech",
    )

    return conn

#gerbang masuknya request

@app.get('/')                   #(.get)function yg diisi dengan url
async def getWelcome():         #function
    return {
        "msg": "sample-fastapi-pg"
    }

#endpoint untuk ambil data dari csv
@app.get('/data')
def getData():
    #membaca data csv
    df=pd.read_csv('data.csv')

    return df.to_dict(orient="records")


#endpoint untuk filter
@app.get('/data/{lokasi}')
def getData(lokasi: str): #parameter diisi oleh filter dan tipe datanya
    #membaca data csv
    df=pd.read_csv('data.csv')

    #filter
    result=df.loc[df.lokasi == lokasi]

    #
    #handle data eror
    if result.shape[0] == 0:
        raise HTTPException(status_code =404, detail="Not Found")
    #respon
    return result.to_dict(orient="records")
    


@app.get('/profile')
async def getProfiles():
    #menghubungkan dengan data base
    connection = getConnection()

    df=pd.read_sql("select * from profiles", connection)

    return df.to_dict(orient="records")


# @app.get(...)
# async def getProfileById():
#     pass


# @app.post(...)
# async def createProfile():
#     pass


# @app.patch(...)
# async def updateProfile():
#     pass


# @app.delete(...)
# async def deleteProfile():
#     pass
