from fastapi import (FastAPI,
                     Request)
from sqlalch_session_maker import SessionMaker
from model import IMDB
import pymysql



app=FastAPI()
session = SessionMaker().get_session()


@app.put('/insert-data-into-db')
async def insert_data(request: Request):
    _data = await request.json()
    session_obj = session()
    for rec in _data:
        session_obj.add(IMDB(
            imdb_id = rec['_id']['$oid'],
            genre = str(rec['genre']),
            director = rec['director'],   
            name = rec['name'],
            imdb_score = rec['imdb_score'],
            popularity = rec['99popularity']
         )     )
        session_obj.commit()
    session_obj.close()
    return{"message":"success"}


# @app.get('/get-data/{__id}')
# async def get_data(__id):
#     session_obj=session()
#     res=session_obj.query(IMDB).filter_by(_id=__id).all()
#     res_data=[(rec.imdb_id,rec.genre,rec.director,rec.name,rec.popularity)for rec in res]
#     session_obj.commit()
#     session_obj.close()
#     return res_data




# @app.post('/update-data/{__id}')
# async def update_data(__id:int,request:Request):
#    body = await request.json()
#    session_obj = session()
#    rec = session_obj.query(IMDB).filter_by(_id=__id).first()
#    rec.director=body['director']
#    session_obj.commit()
#    session_obj.close()
#    return {'message':'update successful'}




# @app.delete('/delete-data/{__id}')
# async def delete_data(__id:int,request:Request):
#     session_obj = session()
#     rec = session_obj.query(IMDB).filter_by(_id=__id).first()
#     session_obj.delete(rec)
#     session_obj.commit()
#     session_obj.close()
#     return{'message':'Delete Successful'}
        


        


if __name__ == '_main_':
    app.run(debug = True)