from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class UserBalances(BaseModel):
    user_id: Optional[int]=None
    current_balance: Optional[float]=None
    lifetime_deposits: Optional[float]=None
    lifetime_withdrawals: Optional[float]=None
    currency_code: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadUserBalances(BaseModel):
    user_id: Optional[int]=None
    current_balance: Optional[float]=None
    lifetime_deposits: Optional[float]=None
    lifetime_withdrawals: Optional[float]=None
    currency_code: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Games(BaseModel):
    game_name: Optional[str]=None
    game_type: Optional[str]=None
    poker_variant: Optional[str]=None
    limit_structure: Optional[str]=None
    small_blind: Optional[float]=None
    big_blind: Optional[float]=None
    rake_percentage: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadGames(BaseModel):
    game_name: Optional[str]=None
    game_type: Optional[str]=None
    poker_variant: Optional[str]=None
    limit_structure: Optional[str]=None
    small_blind: Optional[float]=None
    big_blind: Optional[float]=None
    rake_percentage: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Tournaments(BaseModel):
    game_id: Optional[int]=None
    tournament_name: Optional[str]=None
    buy_in_amount: Optional[float]=None
    fee_amount: Optional[float]=None
    starting_chips: Optional[int]=None
    max_players: Optional[int]=None
    start_time: Optional[Any]=None
    status: Optional[str]=None
    payout_structure_json: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadTournaments(BaseModel):
    game_id: Optional[int]=None
    tournament_name: Optional[str]=None
    buy_in_amount: Optional[float]=None
    fee_amount: Optional[float]=None
    starting_chips: Optional[int]=None
    max_players: Optional[int]=None
    start_time: Optional[Any]=None
    status: Optional[str]=None
    payout_structure_json: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class TournamentRegistrations(BaseModel):
    tournament_id: Optional[int]=None
    user_id: Optional[int]=None
    registration_time: Optional[Any]=None
    finish_rank: Optional[int]=None
    payout_amount: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadTournamentRegistrations(BaseModel):
    tournament_id: Optional[int]=None
    user_id: Optional[int]=None
    registration_time: Optional[Any]=None
    finish_rank: Optional[int]=None
    payout_amount: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Sessions(BaseModel):
    game_id: Optional[int]=None
    tournament_id: Optional[int]=None
    session_type: Optional[str]=None
    table_name: Optional[str]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    current_dealer_seat: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadSessions(BaseModel):
    game_id: Optional[int]=None
    tournament_id: Optional[int]=None
    session_type: Optional[str]=None
    table_name: Optional[str]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    current_dealer_seat: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Hands(BaseModel):
    session_id: Optional[int]=None
    hand_number: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    flop_cards: Optional[str]=None
    turn_card: Optional[str]=None
    river_card: Optional[str]=None
    total_pot_size: Optional[float]=None
    rake_collected: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadHands(BaseModel):
    session_id: Optional[int]=None
    hand_number: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    flop_cards: Optional[str]=None
    turn_card: Optional[str]=None
    river_card: Optional[str]=None
    total_pot_size: Optional[float]=None
    rake_collected: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class PlayerHandDetails(BaseModel):
    hand_id: Optional[int]=None
    user_id: Optional[int]=None
    seat_number: Optional[int]=None
    starting_stack: Optional[float]=None
    hole_cards: Optional[str]=None
    final_stack: Optional[float]=None
    net_gain_loss: Optional[float]=None
    is_winner: Optional[int]=None
    action_log_json: Optional[str]=None
    muck_cards: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadPlayerHandDetails(BaseModel):
    hand_id: Optional[int]=None
    user_id: Optional[int]=None
    seat_number: Optional[int]=None
    starting_stack: Optional[float]=None
    hole_cards: Optional[str]=None
    final_stack: Optional[float]=None
    net_gain_loss: Optional[float]=None
    is_winner: Optional[int]=None
    action_log_json: Optional[str]=None
    muck_cards: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True




class PostUserBalances(BaseModel):
    user_id: Optional[int]=None
    current_balance: Optional[Any]=None
    lifetime_deposits: Optional[Any]=None
    lifetime_withdrawals: Optional[Any]=None
    currency_code: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutUserBalancesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    current_balance: Optional[Any]=None
    lifetime_deposits: Optional[Any]=None
    lifetime_withdrawals: Optional[Any]=None
    currency_code: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutTournamentRegistrationsId(BaseModel):
    id: Optional[int]=None
    tournament_id: Optional[int]=None
    user_id: Optional[int]=None
    registration_time: Optional[str]=None
    finish_rank: Optional[int]=None
    payout_amount: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostSessions(BaseModel):
    game_id: Optional[int]=None
    tournament_id: Optional[int]=None
    session_type: Optional[str]=None
    table_name: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    current_dealer_seat: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutSessionsId(BaseModel):
    id: Optional[int]=None
    game_id: Optional[int]=None
    tournament_id: Optional[int]=None
    session_type: Optional[str]=None
    table_name: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    current_dealer_seat: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostHands(BaseModel):
    session_id: Optional[int]=None
    hand_number: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    flop_cards: Optional[str]=None
    turn_card: Optional[str]=None
    river_card: Optional[str]=None
    total_pot_size: Optional[Any]=None
    rake_collected: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostGames(BaseModel):
    game_name: Optional[str]=None
    game_type: Optional[str]=None
    poker_variant: Optional[str]=None
    limit_structure: Optional[str]=None
    small_blind: Optional[Any]=None
    big_blind: Optional[Any]=None
    rake_percentage: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostTournaments(BaseModel):
    game_id: Optional[int]=None
    tournament_name: Optional[str]=None
    buy_in_amount: Optional[Any]=None
    fee_amount: Optional[Any]=None
    starting_chips: Optional[int]=None
    max_players: Optional[int]=None
    start_time: Optional[str]=None
    status: Optional[str]=None
    payout_structure_json: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutGamesId(BaseModel):
    id: Optional[int]=None
    game_name: Optional[str]=None
    game_type: Optional[str]=None
    poker_variant: Optional[str]=None
    limit_structure: Optional[str]=None
    small_blind: Optional[Any]=None
    big_blind: Optional[Any]=None
    rake_percentage: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostTournamentRegistrations(BaseModel):
    tournament_id: Optional[int]=None
    user_id: Optional[int]=None
    registration_time: Optional[str]=None
    finish_rank: Optional[int]=None
    payout_amount: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostPlayerHandDetails(BaseModel):
    hand_id: Optional[int]=None
    user_id: Optional[int]=None
    seat_number: Optional[int]=None
    starting_stack: Optional[Any]=None
    hole_cards: Optional[str]=None
    final_stack: Optional[Any]=None
    net_gain_loss: Optional[Any]=None
    is_winner: Optional[int]=None
    action_log_json: Optional[str]=None
    muck_cards: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutTournamentsId(BaseModel):
    id: Optional[int]=None
    game_id: Optional[int]=None
    tournament_name: Optional[str]=None
    buy_in_amount: Optional[Any]=None
    fee_amount: Optional[Any]=None
    starting_chips: Optional[int]=None
    max_players: Optional[int]=None
    start_time: Optional[str]=None
    status: Optional[str]=None
    payout_structure_json: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutPlayerHandDetailsId(BaseModel):
    id: Optional[int]=None
    hand_id: Optional[int]=None
    user_id: Optional[int]=None
    seat_number: Optional[int]=None
    starting_stack: Optional[Any]=None
    hole_cards: Optional[str]=None
    final_stack: Optional[Any]=None
    net_gain_loss: Optional[Any]=None
    is_winner: Optional[int]=None
    action_log_json: Optional[str]=None
    muck_cards: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutHandsId(BaseModel):
    id: Optional[int]=None
    session_id: Optional[int]=None
    hand_number: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    flop_cards: Optional[str]=None
    turn_card: Optional[str]=None
    river_card: Optional[str]=None
    total_pot_size: Optional[Any]=None
    rake_collected: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True

