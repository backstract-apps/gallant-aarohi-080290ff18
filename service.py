from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_sessions(db: Session):

    query = db.query(models.Sessions)

    sessions_all = query.all()
    sessions_all = (
        [new_data.to_dict() for new_data in sessions_all]
        if sessions_all
        else sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_all": sessions_all},
    }
    return res


async def get_user_balances_id(db: Session, id: int):

    query = db.query(models.UserBalances)
    query = query.filter(and_(models.UserBalances.id == id))

    user_balances_one = query.first()

    user_balances_one = (
        (
            user_balances_one.to_dict()
            if hasattr(user_balances_one, "to_dict")
            else vars(user_balances_one)
        )
        if user_balances_one
        else user_balances_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_balances_one": user_balances_one},
    }
    return res


async def post_user_balances(db: Session, raw_data: schemas.PostUserBalances):
    user_id: int = raw_data.user_id
    current_balance: float = raw_data.current_balance
    lifetime_deposits: float = raw_data.lifetime_deposits
    lifetime_withdrawals: float = raw_data.lifetime_withdrawals
    currency_code: str = raw_data.currency_code
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "user_id": user_id,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "currency_code": currency_code,
        "current_balance": current_balance,
        "lifetime_deposits": lifetime_deposits,
        "lifetime_withdrawals": lifetime_withdrawals,
    }
    new_user_balances = models.UserBalances(**record_to_be_added)
    db.add(new_user_balances)
    db.commit()
    db.refresh(new_user_balances)
    user_balances_inserted_record = new_user_balances.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_balances_inserted_record": user_balances_inserted_record},
    }
    return res


async def put_user_balances_id(db: Session, raw_data: schemas.PutUserBalancesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    current_balance: float = raw_data.current_balance
    lifetime_deposits: float = raw_data.lifetime_deposits
    lifetime_withdrawals: float = raw_data.lifetime_withdrawals
    currency_code: str = raw_data.currency_code
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.UserBalances)
    query = query.filter(and_(models.UserBalances.id == id))
    user_balances_edited_record = query.first()

    if user_balances_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "currency_code": currency_code,
            "current_balance": current_balance,
            "lifetime_deposits": lifetime_deposits,
            "lifetime_withdrawals": lifetime_withdrawals,
        }.items():
            setattr(user_balances_edited_record, key, value)

        db.commit()
        db.refresh(user_balances_edited_record)

        user_balances_edited_record = (
            user_balances_edited_record.to_dict()
            if hasattr(user_balances_edited_record, "to_dict")
            else vars(user_balances_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_balances_edited_record": user_balances_edited_record},
    }
    return res


async def get_games(db: Session):

    query = db.query(models.Games)

    games_all = query.all()
    games_all = (
        [new_data.to_dict() for new_data in games_all] if games_all else games_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_all": games_all},
    }
    return res


async def get_tournaments_id(db: Session, id: int):

    query = db.query(models.Tournaments)
    query = query.filter(and_(models.Tournaments.id == id))

    tournaments_one = query.first()

    tournaments_one = (
        (
            tournaments_one.to_dict()
            if hasattr(tournaments_one, "to_dict")
            else vars(tournaments_one)
        )
        if tournaments_one
        else tournaments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tournaments_one": tournaments_one},
    }
    return res


async def put_tournament_registrations_id(
    db: Session, raw_data: schemas.PutTournamentRegistrationsId
):
    id: int = raw_data.id
    tournament_id: int = raw_data.tournament_id
    user_id: int = raw_data.user_id
    registration_time: str = raw_data.registration_time
    finish_rank: int = raw_data.finish_rank
    payout_amount: float = raw_data.payout_amount
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.TournamentRegistrations)
    query = query.filter(and_(models.TournamentRegistrations.id == id))
    tournament_registrations_edited_record = query.first()

    if tournament_registrations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "finish_rank": finish_rank,
            "payout_amount": payout_amount,
            "tournament_id": tournament_id,
            "registration_time": registration_time,
        }.items():
            setattr(tournament_registrations_edited_record, key, value)

        db.commit()
        db.refresh(tournament_registrations_edited_record)

        tournament_registrations_edited_record = (
            tournament_registrations_edited_record.to_dict()
            if hasattr(tournament_registrations_edited_record, "to_dict")
            else vars(tournament_registrations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "tournament_registrations_edited_record": tournament_registrations_edited_record
        },
    }
    return res


async def get_user_balances(db: Session):

    query = db.query(models.UserBalances)

    user_balances_all = query.all()
    user_balances_all = (
        [new_data.to_dict() for new_data in user_balances_all]
        if user_balances_all
        else user_balances_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_balances_all": user_balances_all},
    }
    return res


async def post_sessions(db: Session, raw_data: schemas.PostSessions):
    game_id: int = raw_data.game_id
    tournament_id: int = raw_data.tournament_id
    session_type: str = raw_data.session_type
    table_name: str = raw_data.table_name
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    current_dealer_seat: int = raw_data.current_dealer_seat
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "status": status,
        "game_id": game_id,
        "end_time": end_time,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "start_time": start_time,
        "table_name": table_name,
        "updated_at": updated_at,
        "session_type": session_type,
        "tournament_id": tournament_id,
        "current_dealer_seat": current_dealer_seat,
    }
    new_sessions = models.Sessions(**record_to_be_added)
    db.add(new_sessions)
    db.commit()
    db.refresh(new_sessions)
    sessions_inserted_record = new_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_inserted_record": sessions_inserted_record},
    }
    return res


async def put_sessions_id(db: Session, raw_data: schemas.PutSessionsId):
    id: int = raw_data.id
    game_id: int = raw_data.game_id
    tournament_id: int = raw_data.tournament_id
    session_type: str = raw_data.session_type
    table_name: str = raw_data.table_name
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    current_dealer_seat: int = raw_data.current_dealer_seat
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Sessions)
    query = query.filter(and_(models.Sessions.id == id))
    sessions_edited_record = query.first()

    if sessions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "game_id": game_id,
            "end_time": end_time,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "start_time": start_time,
            "table_name": table_name,
            "updated_at": updated_at,
            "session_type": session_type,
            "tournament_id": tournament_id,
            "current_dealer_seat": current_dealer_seat,
        }.items():
            setattr(sessions_edited_record, key, value)

        db.commit()
        db.refresh(sessions_edited_record)

        sessions_edited_record = (
            sessions_edited_record.to_dict()
            if hasattr(sessions_edited_record, "to_dict")
            else vars(sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_edited_record": sessions_edited_record},
    }
    return res


async def delete_sessions_id(db: Session, id: int):

    query = db.query(models.Sessions)
    query = query.filter(and_(models.Sessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sessions_deleted = record_to_delete.to_dict()
    else:
        sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_deleted": sessions_deleted},
    }
    return res


async def get_hands(db: Session):

    query = db.query(models.Hands)

    hands_all = query.all()
    hands_all = (
        [new_data.to_dict() for new_data in hands_all] if hands_all else hands_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hands_all": hands_all},
    }
    return res


async def post_hands(db: Session, raw_data: schemas.PostHands):
    session_id: int = raw_data.session_id
    hand_number: int = raw_data.hand_number
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    flop_cards: str = raw_data.flop_cards
    turn_card: str = raw_data.turn_card
    river_card: str = raw_data.river_card
    total_pot_size: float = raw_data.total_pot_size
    rake_collected: float = raw_data.rake_collected
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "status": status,
        "end_time": end_time,
        "turn_card": turn_card,
        "created_at": created_at,
        "flop_cards": flop_cards,
        "is_deleted": is_deleted,
        "river_card": river_card,
        "session_id": session_id,
        "start_time": start_time,
        "updated_at": updated_at,
        "hand_number": hand_number,
        "rake_collected": rake_collected,
        "total_pot_size": total_pot_size,
    }
    new_hands = models.Hands(**record_to_be_added)
    db.add(new_hands)
    db.commit()
    db.refresh(new_hands)
    hands_inserted_record = new_hands.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hands_inserted_record": hands_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    last_login_at: str = raw_data.last_login_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "email": email,
        "status": status,
        "username": username,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "last_login_at": last_login_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_hands_id(db: Session, id: int):

    query = db.query(models.Hands)
    query = query.filter(and_(models.Hands.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        hands_deleted = record_to_delete.to_dict()
    else:
        hands_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hands_deleted": hands_deleted},
    }
    return res


async def get_games_id(db: Session, id: int):

    query = db.query(models.Games)
    query = query.filter(and_(models.Games.id == id))

    games_one = query.first()

    games_one = (
        (games_one.to_dict() if hasattr(games_one, "to_dict") else vars(games_one))
        if games_one
        else games_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_one": games_one},
    }
    return res


async def post_games(db: Session, raw_data: schemas.PostGames):
    game_name: str = raw_data.game_name
    game_type: str = raw_data.game_type
    poker_variant: str = raw_data.poker_variant
    limit_structure: str = raw_data.limit_structure
    small_blind: float = raw_data.small_blind
    big_blind: float = raw_data.big_blind
    rake_percentage: float = raw_data.rake_percentage
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "status": status,
        "big_blind": big_blind,
        "game_name": game_name,
        "game_type": game_type,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "small_blind": small_blind,
        "poker_variant": poker_variant,
        "limit_structure": limit_structure,
        "rake_percentage": rake_percentage,
    }
    new_games = models.Games(**record_to_be_added)
    db.add(new_games)
    db.commit()
    db.refresh(new_games)
    games_inserted_record = new_games.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_inserted_record": games_inserted_record},
    }
    return res


async def delete_games_id(db: Session, id: int):

    query = db.query(models.Games)
    query = query.filter(and_(models.Games.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        games_deleted = record_to_delete.to_dict()
    else:
        games_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_deleted": games_deleted},
    }
    return res


async def post_tournaments(db: Session, raw_data: schemas.PostTournaments):
    game_id: int = raw_data.game_id
    tournament_name: str = raw_data.tournament_name
    buy_in_amount: float = raw_data.buy_in_amount
    fee_amount: float = raw_data.fee_amount
    starting_chips: int = raw_data.starting_chips
    max_players: int = raw_data.max_players
    start_time: str = raw_data.start_time
    status: str = raw_data.status
    payout_structure_json: str = raw_data.payout_structure_json
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "status": status,
        "game_id": game_id,
        "created_at": created_at,
        "fee_amount": fee_amount,
        "is_deleted": is_deleted,
        "start_time": start_time,
        "updated_at": updated_at,
        "max_players": max_players,
        "buy_in_amount": buy_in_amount,
        "starting_chips": starting_chips,
        "tournament_name": tournament_name,
        "payout_structure_json": payout_structure_json,
    }
    new_tournaments = models.Tournaments(**record_to_be_added)
    db.add(new_tournaments)
    db.commit()
    db.refresh(new_tournaments)
    tournaments_inserted_record = new_tournaments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tournaments_inserted_record": tournaments_inserted_record},
    }
    return res


async def put_games_id(db: Session, raw_data: schemas.PutGamesId):
    id: int = raw_data.id
    game_name: str = raw_data.game_name
    game_type: str = raw_data.game_type
    poker_variant: str = raw_data.poker_variant
    limit_structure: str = raw_data.limit_structure
    small_blind: float = raw_data.small_blind
    big_blind: float = raw_data.big_blind
    rake_percentage: float = raw_data.rake_percentage
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Games)
    query = query.filter(and_(models.Games.id == id))
    games_edited_record = query.first()

    if games_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "big_blind": big_blind,
            "game_name": game_name,
            "game_type": game_type,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "small_blind": small_blind,
            "poker_variant": poker_variant,
            "limit_structure": limit_structure,
            "rake_percentage": rake_percentage,
        }.items():
            setattr(games_edited_record, key, value)

        db.commit()
        db.refresh(games_edited_record)

        games_edited_record = (
            games_edited_record.to_dict()
            if hasattr(games_edited_record, "to_dict")
            else vars(games_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_edited_record": games_edited_record},
    }
    return res


async def post_tournament_registrations(
    db: Session, raw_data: schemas.PostTournamentRegistrations
):
    tournament_id: int = raw_data.tournament_id
    user_id: int = raw_data.user_id
    registration_time: str = raw_data.registration_time
    finish_rank: int = raw_data.finish_rank
    payout_amount: float = raw_data.payout_amount
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "finish_rank": finish_rank,
        "payout_amount": payout_amount,
        "tournament_id": tournament_id,
        "registration_time": registration_time,
    }
    new_tournament_registrations = models.TournamentRegistrations(**record_to_be_added)
    db.add(new_tournament_registrations)
    db.commit()
    db.refresh(new_tournament_registrations)
    tournament_registrations_inserted_record = new_tournament_registrations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "tournament_registrations_inserted_record": tournament_registrations_inserted_record
        },
    }
    return res


async def delete_tournament_registrations_id(db: Session, id: int):

    query = db.query(models.TournamentRegistrations)
    query = query.filter(and_(models.TournamentRegistrations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tournament_registrations_deleted = record_to_delete.to_dict()
    else:
        tournament_registrations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tournament_registrations_deleted": tournament_registrations_deleted},
    }
    return res


async def get_tournaments(db: Session):

    query = db.query(models.Tournaments)

    tournaments_all = query.all()
    tournaments_all = (
        [new_data.to_dict() for new_data in tournaments_all]
        if tournaments_all
        else tournaments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tournaments_all": tournaments_all},
    }
    return res


async def get_player_hand_details_id(db: Session, id: int):

    query = db.query(models.PlayerHandDetails)
    query = query.filter(and_(models.PlayerHandDetails.id == id))

    player_hand_details_one = query.first()

    player_hand_details_one = (
        (
            player_hand_details_one.to_dict()
            if hasattr(player_hand_details_one, "to_dict")
            else vars(player_hand_details_one)
        )
        if player_hand_details_one
        else player_hand_details_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_hand_details_one": player_hand_details_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    last_login_at: str = raw_data.last_login_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "username": username,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "last_login_at": last_login_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_player_hand_details(db: Session):

    query = db.query(models.PlayerHandDetails)

    player_hand_details_all = query.all()
    player_hand_details_all = (
        [new_data.to_dict() for new_data in player_hand_details_all]
        if player_hand_details_all
        else player_hand_details_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_hand_details_all": player_hand_details_all},
    }
    return res


async def get_sessions_id(db: Session, id: int):

    query = db.query(models.Sessions)
    query = query.filter(and_(models.Sessions.id == id))

    sessions_one = query.first()

    sessions_one = (
        (
            sessions_one.to_dict()
            if hasattr(sessions_one, "to_dict")
            else vars(sessions_one)
        )
        if sessions_one
        else sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_one": sessions_one},
    }
    return res


async def post_player_hand_details(
    db: Session, raw_data: schemas.PostPlayerHandDetails
):
    hand_id: int = raw_data.hand_id
    user_id: int = raw_data.user_id
    seat_number: int = raw_data.seat_number
    starting_stack: float = raw_data.starting_stack
    hole_cards: str = raw_data.hole_cards
    final_stack: float = raw_data.final_stack
    net_gain_loss: float = raw_data.net_gain_loss
    is_winner: int = raw_data.is_winner
    action_log_json: str = raw_data.action_log_json
    muck_cards: str = raw_data.muck_cards
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "hand_id": hand_id,
        "user_id": user_id,
        "is_winner": is_winner,
        "created_at": created_at,
        "hole_cards": hole_cards,
        "is_deleted": is_deleted,
        "muck_cards": muck_cards,
        "updated_at": updated_at,
        "final_stack": final_stack,
        "seat_number": seat_number,
        "net_gain_loss": net_gain_loss,
        "starting_stack": starting_stack,
        "action_log_json": action_log_json,
    }
    new_player_hand_details = models.PlayerHandDetails(**record_to_be_added)
    db.add(new_player_hand_details)
    db.commit()
    db.refresh(new_player_hand_details)
    player_hand_details_inserted_record = new_player_hand_details.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "player_hand_details_inserted_record": player_hand_details_inserted_record
        },
    }
    return res


async def put_tournaments_id(db: Session, raw_data: schemas.PutTournamentsId):
    id: int = raw_data.id
    game_id: int = raw_data.game_id
    tournament_name: str = raw_data.tournament_name
    buy_in_amount: float = raw_data.buy_in_amount
    fee_amount: float = raw_data.fee_amount
    starting_chips: int = raw_data.starting_chips
    max_players: int = raw_data.max_players
    start_time: str = raw_data.start_time
    status: str = raw_data.status
    payout_structure_json: str = raw_data.payout_structure_json
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Tournaments)
    query = query.filter(and_(models.Tournaments.id == id))
    tournaments_edited_record = query.first()

    if tournaments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "game_id": game_id,
            "created_at": created_at,
            "fee_amount": fee_amount,
            "is_deleted": is_deleted,
            "start_time": start_time,
            "updated_at": updated_at,
            "max_players": max_players,
            "buy_in_amount": buy_in_amount,
            "starting_chips": starting_chips,
            "tournament_name": tournament_name,
            "payout_structure_json": payout_structure_json,
        }.items():
            setattr(tournaments_edited_record, key, value)

        db.commit()
        db.refresh(tournaments_edited_record)

        tournaments_edited_record = (
            tournaments_edited_record.to_dict()
            if hasattr(tournaments_edited_record, "to_dict")
            else vars(tournaments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tournaments_edited_record": tournaments_edited_record},
    }
    return res


async def get_tournament_registrations(db: Session):

    query = db.query(models.TournamentRegistrations)

    tournament_registrations_all = query.all()
    tournament_registrations_all = (
        [new_data.to_dict() for new_data in tournament_registrations_all]
        if tournament_registrations_all
        else tournament_registrations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tournament_registrations_all": tournament_registrations_all},
    }
    return res


async def put_player_hand_details_id(
    db: Session, raw_data: schemas.PutPlayerHandDetailsId
):
    id: int = raw_data.id
    hand_id: int = raw_data.hand_id
    user_id: int = raw_data.user_id
    seat_number: int = raw_data.seat_number
    starting_stack: float = raw_data.starting_stack
    hole_cards: str = raw_data.hole_cards
    final_stack: float = raw_data.final_stack
    net_gain_loss: float = raw_data.net_gain_loss
    is_winner: int = raw_data.is_winner
    action_log_json: str = raw_data.action_log_json
    muck_cards: str = raw_data.muck_cards
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.PlayerHandDetails)
    query = query.filter(and_(models.PlayerHandDetails.id == id))
    player_hand_details_edited_record = query.first()

    if player_hand_details_edited_record:
        for key, value in {
            "id": id,
            "hand_id": hand_id,
            "user_id": user_id,
            "is_winner": is_winner,
            "created_at": created_at,
            "hole_cards": hole_cards,
            "is_deleted": is_deleted,
            "muck_cards": muck_cards,
            "updated_at": updated_at,
            "final_stack": final_stack,
            "seat_number": seat_number,
            "net_gain_loss": net_gain_loss,
            "starting_stack": starting_stack,
            "action_log_json": action_log_json,
        }.items():
            setattr(player_hand_details_edited_record, key, value)

        db.commit()
        db.refresh(player_hand_details_edited_record)

        player_hand_details_edited_record = (
            player_hand_details_edited_record.to_dict()
            if hasattr(player_hand_details_edited_record, "to_dict")
            else vars(player_hand_details_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "player_hand_details_edited_record": player_hand_details_edited_record
        },
    }
    return res


async def get_hands_id(db: Session, id: int):

    query = db.query(models.Hands)
    query = query.filter(and_(models.Hands.id == id))

    hands_one = query.first()

    hands_one = (
        (hands_one.to_dict() if hasattr(hands_one, "to_dict") else vars(hands_one))
        if hands_one
        else hands_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hands_one": hands_one},
    }
    return res


async def put_hands_id(db: Session, raw_data: schemas.PutHandsId):
    id: int = raw_data.id
    session_id: int = raw_data.session_id
    hand_number: int = raw_data.hand_number
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    flop_cards: str = raw_data.flop_cards
    turn_card: str = raw_data.turn_card
    river_card: str = raw_data.river_card
    total_pot_size: float = raw_data.total_pot_size
    rake_collected: float = raw_data.rake_collected
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Hands)
    query = query.filter(and_(models.Hands.id == id))
    hands_edited_record = query.first()

    if hands_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "end_time": end_time,
            "turn_card": turn_card,
            "created_at": created_at,
            "flop_cards": flop_cards,
            "is_deleted": is_deleted,
            "river_card": river_card,
            "session_id": session_id,
            "start_time": start_time,
            "updated_at": updated_at,
            "hand_number": hand_number,
            "rake_collected": rake_collected,
            "total_pot_size": total_pot_size,
        }.items():
            setattr(hands_edited_record, key, value)

        db.commit()
        db.refresh(hands_edited_record)

        hands_edited_record = (
            hands_edited_record.to_dict()
            if hasattr(hands_edited_record, "to_dict")
            else vars(hands_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hands_edited_record": hands_edited_record},
    }
    return res


async def get_tournament_registrations_id(db: Session, id: int):

    query = db.query(models.TournamentRegistrations)
    query = query.filter(and_(models.TournamentRegistrations.id == id))

    tournament_registrations_one = query.first()

    tournament_registrations_one = (
        (
            tournament_registrations_one.to_dict()
            if hasattr(tournament_registrations_one, "to_dict")
            else vars(tournament_registrations_one)
        )
        if tournament_registrations_one
        else tournament_registrations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tournament_registrations_one": tournament_registrations_one},
    }
    return res


async def delete_user_balances_id(db: Session, id: int):

    query = db.query(models.UserBalances)
    query = query.filter(and_(models.UserBalances.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_balances_deleted = record_to_delete.to_dict()
    else:
        user_balances_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_balances_deleted": user_balances_deleted},
    }
    return res


async def delete_player_hand_details_id(db: Session, id: int):

    query = db.query(models.PlayerHandDetails)
    query = query.filter(and_(models.PlayerHandDetails.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        player_hand_details_deleted = record_to_delete.to_dict()
    else:
        player_hand_details_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_hand_details_deleted": player_hand_details_deleted},
    }
    return res


async def delete_tournaments_id(db: Session, id: int):

    query = db.query(models.Tournaments)
    query = query.filter(and_(models.Tournaments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tournaments_deleted = record_to_delete.to_dict()
    else:
        tournaments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tournaments_deleted": tournaments_deleted},
    }
    return res
