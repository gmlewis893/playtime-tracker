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
|id|Primary key|
|name|steam, epic etc.|
|created_at|Creation timestamp|

### games
Your game library
|Column|Description|
|---|---|
|id|Internal primary key|
|source_id|source foreign key|
|external_id|e.g. Steam App ID|
|name|Game name|
|icon_url|Game artwork|
|created_at|First discovered|

Unique constraint on (`source_id`, `external_id`)

### snapshots
Represents an individual collection run.
|Column|Description|
|---|---|
|id|Primary key|
|source_id|Data source|
|collected_at|Collection timestamp|
|status|success / failed|
|metadata|Optional JSON metadata|

### snapshot_games
Stores the playtime recorded for each game during a collection.
|Column|Description|
|---|---|
|id|Primary key|
|snapshot_id|Snapshot relationship|
|game_id|Game relationship|
|playtime_minutes|Cumulative playtime|

### playtime_deltas
Stores the calculated difference between snapshots.
|Column|Description|
|---|---|
|id|Primary key|
|game_id|Game relationship|
|snapshot_id|Latest snapshot|
|interval_start|Previous collection time|
|interval_end|Current collection time|
|playtime_minutes|Playtime gained|

