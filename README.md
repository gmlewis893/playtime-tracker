# initial setup
Create `.env` file

Run the following commands:
`python -m venv .venv` (optional, recommended)

```
pip install -r requirements.txt
alembic upgrade head
```
# commands
### migrations
```
alembic revision --autogenerate -m "message"
alembic upgrade head
```

# tables
### sources
Tracks origin of data
| Column | Description |
|---|---|
|id|int PK|
|name|str|
|code|str|
|created_at|datetime|
|updated_at|datetime|

### games
Your game library
|Column|Description|
|---|---|
|id|int PK|
|source_id|int FK|
|external_id|str|
|name|str|
|created_at|datetime|
|updated_at|datetime|

Unique constraint on (`source_id`, `external_id`)

### snapshots
Represents an individual collection run.
|Column|Description|
|---|---|
|id|int PK|
|source_id|int FK|
|collected_at|datetime|
|status|str|
|metadata|JSON|

### snapshot_games
Stores the playtime recorded for each game during a collection.
|Column|Description|
|---|---|
|id|int PK|
|snapshot_id|int FK|
|game_id|int FK|
|playtime_minutes|int|

Unique constraint on (`snapshot_id`, `game_id`)

### playtime_deltas
Stores the calculated difference between snapshots.
|Column|Description|
|---|---|
|id|int PK|
|current_snapshot_game|int FK|
|previous_snapshot_game|int FK|
|playtime_minutes|int|

Unique constraint on (`current_snapshot_game_id`, `previous_snapshot_game_id`)

Check constraint on (`playtime_minutes` >= 0)

Check constraint on (`current_snapshot_game_id` != `previous_snapshot_game_id`)
