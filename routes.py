from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/sessions/')
async def get_sessions(db: Session = Depends(get_db)):
    try:
        return await service.get_sessions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_balances/id/')
async def get_user_balances_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_balances_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user_balances/')
async def post_user_balances(raw_data: schemas.PostUserBalances, db: Session = Depends(get_db)):
    try:
        return await service.post_user_balances(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_balances/id/')
async def put_user_balances_id(raw_data: schemas.PutUserBalancesId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_balances_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/games/')
async def get_games(db: Session = Depends(get_db)):
    try:
        return await service.get_games(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tournaments/id/')
async def get_tournaments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_tournaments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/tournament_registrations/id/')
async def put_tournament_registrations_id(raw_data: schemas.PutTournamentRegistrationsId, db: Session = Depends(get_db)):
    try:
        return await service.put_tournament_registrations_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_balances/')
async def get_user_balances(db: Session = Depends(get_db)):
    try:
        return await service.get_user_balances(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/sessions/')
async def post_sessions(raw_data: schemas.PostSessions, db: Session = Depends(get_db)):
    try:
        return await service.post_sessions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/sessions/id/')
async def put_sessions_id(raw_data: schemas.PutSessionsId, db: Session = Depends(get_db)):
    try:
        return await service.put_sessions_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/sessions/id/')
async def delete_sessions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_sessions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/hands/')
async def get_hands(db: Session = Depends(get_db)):
    try:
        return await service.get_hands(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/hands/')
async def post_hands(raw_data: schemas.PostHands, db: Session = Depends(get_db)):
    try:
        return await service.post_hands(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/hands/id/')
async def delete_hands_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_hands_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/games/id/')
async def get_games_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_games_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/games/')
async def post_games(raw_data: schemas.PostGames, db: Session = Depends(get_db)):
    try:
        return await service.post_games(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/games/id/')
async def delete_games_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_games_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/tournaments/')
async def post_tournaments(raw_data: schemas.PostTournaments, db: Session = Depends(get_db)):
    try:
        return await service.post_tournaments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/games/id/')
async def put_games_id(raw_data: schemas.PutGamesId, db: Session = Depends(get_db)):
    try:
        return await service.put_games_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/tournament_registrations/')
async def post_tournament_registrations(raw_data: schemas.PostTournamentRegistrations, db: Session = Depends(get_db)):
    try:
        return await service.post_tournament_registrations(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/tournament_registrations/id/')
async def delete_tournament_registrations_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_tournament_registrations_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tournaments/')
async def get_tournaments(db: Session = Depends(get_db)):
    try:
        return await service.get_tournaments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/player_hand_details/id/')
async def get_player_hand_details_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_player_hand_details_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/player_hand_details/')
async def get_player_hand_details(db: Session = Depends(get_db)):
    try:
        return await service.get_player_hand_details(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/sessions/id/')
async def get_sessions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_sessions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/player_hand_details/')
async def post_player_hand_details(raw_data: schemas.PostPlayerHandDetails, db: Session = Depends(get_db)):
    try:
        return await service.post_player_hand_details(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/tournaments/id/')
async def put_tournaments_id(raw_data: schemas.PutTournamentsId, db: Session = Depends(get_db)):
    try:
        return await service.put_tournaments_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tournament_registrations/')
async def get_tournament_registrations(db: Session = Depends(get_db)):
    try:
        return await service.get_tournament_registrations(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/player_hand_details/id/')
async def put_player_hand_details_id(raw_data: schemas.PutPlayerHandDetailsId, db: Session = Depends(get_db)):
    try:
        return await service.put_player_hand_details_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/hands/id/')
async def get_hands_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_hands_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/hands/id/')
async def put_hands_id(raw_data: schemas.PutHandsId, db: Session = Depends(get_db)):
    try:
        return await service.put_hands_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tournament_registrations/id/')
async def get_tournament_registrations_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_tournament_registrations_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_balances/id/')
async def delete_user_balances_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_balances_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/player_hand_details/id/')
async def delete_player_hand_details_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_player_hand_details_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/tournaments/id/')
async def delete_tournaments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_tournaments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

