from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    avatar_url = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    last_login_at = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class UserBalances(Base):
    __tablename__ = 'user_balances'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    current_balance = Column(Float, primary_key=False )
    lifetime_deposits = Column(Float, primary_key=False )
    lifetime_withdrawals = Column(Float, primary_key=False )
    currency_code = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Games(Base):
    __tablename__ = 'games'
    id = Column(Integer, primary_key=True, autoincrement=True )
    game_name = Column(String, primary_key=False )
    game_type = Column(String, primary_key=False )
    poker_variant = Column(String, primary_key=False )
    limit_structure = Column(String, primary_key=False )
    small_blind = Column(Float, primary_key=False )
    big_blind = Column(Float, primary_key=False )
    rake_percentage = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Tournaments(Base):
    __tablename__ = 'tournaments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    game_id = Column(Integer, primary_key=False )
    tournament_name = Column(String, primary_key=False )
    buy_in_amount = Column(Float, primary_key=False )
    fee_amount = Column(Float, primary_key=False )
    starting_chips = Column(Integer, primary_key=False )
    max_players = Column(Integer, primary_key=False )
    start_time = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    payout_structure_json = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class TournamentRegistrations(Base):
    __tablename__ = 'tournament_registrations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    tournament_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    registration_time = Column(String, primary_key=False )
    finish_rank = Column(Integer, primary_key=False )
    payout_amount = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Sessions(Base):
    __tablename__ = 'sessions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    game_id = Column(Integer, primary_key=False )
    tournament_id = Column(Integer, primary_key=False )
    session_type = Column(String, primary_key=False )
    table_name = Column(String, primary_key=False )
    start_time = Column(String, primary_key=False )
    end_time = Column(String, primary_key=False )
    current_dealer_seat = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Hands(Base):
    __tablename__ = 'hands'
    id = Column(Integer, primary_key=True, autoincrement=True )
    session_id = Column(Integer, primary_key=False )
    hand_number = Column(Integer, primary_key=False )
    start_time = Column(String, primary_key=False )
    end_time = Column(String, primary_key=False )
    flop_cards = Column(String, primary_key=False )
    turn_card = Column(String, primary_key=False )
    river_card = Column(String, primary_key=False )
    total_pot_size = Column(Float, primary_key=False )
    rake_collected = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class PlayerHandDetails(Base):
    __tablename__ = 'player_hand_details'
    id = Column(Integer, primary_key=True, autoincrement=True )
    hand_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    seat_number = Column(Integer, primary_key=False )
    starting_stack = Column(Float, primary_key=False )
    hole_cards = Column(String, primary_key=False )
    final_stack = Column(Float, primary_key=False )
    net_gain_loss = Column(Float, primary_key=False )
    is_winner = Column(Integer, primary_key=False )
    action_log_json = Column(String, primary_key=False )
    muck_cards = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


