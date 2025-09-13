# Warehouse Management Tool 🏭📦  

A simple but robust **location & inventory management tool** written in **Python 3.11**.  
It supports registering/deregistering warehouse locations, managing inventories, and transferring stock – with persistent state stored in a JSON file.  

This is designed as a **command-line tool** (reads from `stdin`, writes to `stdout`) and can run both **locally** and inside **Docker**.

---

## ✨ Features  
- **Location management** → Register/unregister warehouse locations.  
- **Inventory management** → Increment, decrement, transfer between locations.  
- **Import/Export** → JSON or CSV file import/export support.  
- **Persistence** → State stored in a configurable JSON file, handled safely with `filelock` for concurrency.  
- **Configurable state file** → Defaults to `warehouse_state.json`, but you can override it via `.env`.  
- **Tested** → Unit tests with `pytest`.  
- **Dockerized** → Ready-to-run with `docker-compose`.  

---

## ⚙️ Design Decisions  

- **Data structure** → Used a Python `dict` for locations and inventories.  
  - Fast lookups (O(1) average).  
  - Natural mapping of `location_id → {item_id → quantity}`.
  - Example data:
  ```json
  {
    "locations": {
      "LA": { "IA": 5, "IB": 10 }
    }
  }

- **Persistence format** → Chose **JSON** because it’s human-readable, simple, and fits the requirements.  
  - For large-scale usage, I’d switch to a database (e.g., PostgreSQL).  

- **File concurrency** → Used [`filelock`](https://pypi.org/project/filelock/) to safely handle multiple processes accessing the state file.  

- **Configurable state file** → Instead of hardcoding, I allowed configuration via a `.env` file (`STATE_FILE_PATH=/warehouse/data/myfile.json`).  
  - Why? In production setups, different environments (dev/staging/prod) may use different persistence files or mounted volumes.  
  - Keeps it flexible and avoids accidental state sharing.  

- **CLI parsing** → Implemented with `argparse` for clarity and future extensibility.  

- **Testing** → `pytest` for lightweight, readable unit tests.  

---

## 🚀 How to Run  
This tool is designed to run on any computer with Python 3.11+ or with Docker.

### Local Run  
```bash
# Install dependencies
pip install -r requirements.txt

# Run tool (reads commands from stdin)
python main.py
```
Optionally, specify a custom env file:

```bash

STATE_FILE_PATH=/warehouse/data/custom.json
```

### Docker Run  
```bash

docker-compose build
docker-compose run warehouse
```

The state file is volume-mounted into `./warehouse/data` for persistence.  

---

## 💻 Usage  

Commands supported (one per line):  

```
LOCATION REGISTER <LOCATION_ID>
LOCATION UNREGISTER <LOCATION_ID>
INVENTORY INCREMENT <LOCATION_ID> <ITEM_ID> <QUANTITY>
INVENTORY DECREMENT <LOCATION_ID> <ITEM_ID> <QUANTITY>
INVENTORY TRANSFER <SRC_LOCATION_ID> <DEST_LOCATION_ID> <ITEM_ID> <QUANTITY>
INVENTORY OBSERVE <LOCATION_ID>
IMPORT JSON <PATH>
IMPORT CSV <PATH>
EXPORT JSON <PATH>
EXPORT CSV <PATH>
```

---

## 🧪 Testing  

```bash

PYTHONPATH=. pytest -v
```

---

## 🔮 Future Improvements  

- **Optimized persistence** → Currently state is written to disk after each modification.  
  - Can improve performance by batching writes (save only when a "dirty" flag is set).  
- **Logging** → Add structured logging for better observability.
- **Database support** → Switch persistence to PostgreSQL or SQLite for large-scale usage.

---

## 📂 Project Structure  

```
.
├── /warehouse/main.py           # Entry point: parses CLI args, reads commands, runs service
├── /warehouse/data/             # Default folder for persisted state files
├── /warehouse/managers/         # Business logic split into File, Inventory & Location managers
├── /warehouse/warehouse.py      # Core Warehouse class (orchestrates managers & state)
├── /warehouse/helpers.py        # Utility/helper functions
├── /warehouse/validations.py    # Validation logic & custom exception classes
├── tests/                       # pytest unit tests
├── requirements.txt             # Python dependencies
├── pyproject.toml               # Project metadata & build configuration
├── docker-compose.yml           # Docker Compose service definition (with volume mount)
├── Dockerfile                   # Image build config
├── .env                         # Optional state file configuration (STATE_FILE_PATH)
└── README.md                    # Project documentation
```

---

## 📝 Notes  

This project is intentionally kept simple but **production-aware**:  
- Concurrency safe (via filelock).  
- Environment configurable.  
- Import/export ready for integrations.  

It can scale from a **small CLI tool** → to a **service backed by a database** with minimal redesign.  
