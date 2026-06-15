# 🔧 Mechanic Shop API — Advanced

An advanced REST API for a mechanic shop, built with **Flask** using the **Application
Factory Pattern** and **Blueprints**. This version adds **rate limiting**, **caching**,
**token authentication (JWT)**, **advanced queries**, and an **inventory** resource.

## 🧱 Structure

```
mechanic_shop_api/
├── app/
│   ├── __init__.py              # create_app() — Application Factory
│   ├── models.py                # Customer, Mechanic, ServiceTicket, Inventory + junctions
│   ├── extensions.py            # Marshmallow, Limiter (rate limit), Cache
│   ├── utils/
│   │   └── util.py              # encode_token() + @token_required wrapper (JWT)
│   └── blueprints/
│       ├── customer/            # CRUD + login + my-tickets (token)
│       ├── mechanic/            # CRUD + popular
│       ├── service_ticket/      # CRUD + edit + assign/remove mechanic + add-part
│       └── inventory/           # CRUD
├── config.py
├── flask_app.py                 # entry point
├── requirements.txt
└── mechanic_shop_api.postman_collection.json
```

## 🗃️ Models

- **Customer** — `id, name, email, phone, password`; has many service tickets.
- **Mechanic** — `id, name, email, phone, salary`; many-to-many with tickets.
- **ServiceTicket** — `id, VIN, service_date, service_desc, customer_id`; many-to-many
  with mechanics and with inventory parts.
- **Inventory** — `id, name, price`; many-to-many with service tickets (junction table
  `service_inventory`).

## 🚀 Setup & run

> Requires **Python 3.10+**.

```bash
pip install -r requirements.txt
python flask_app.py
```

The API starts at **http://127.0.0.1:5000** and creates a local SQLite database
(`mechanic_shop.db`) automatically. To use MySQL instead, edit `config.py`.

## ✨ Advanced features

- **Rate limiting** (Flask-Limiter): a default limit on every route, plus a stricter
  `5 per minute` on `POST /customers/`.
- **Caching** (Flask-Caching): `GET /mechanics/` is cached for 30 seconds.
- **Token auth** (python-jose / JWT): login returns a token; protected routes require a
  `Bearer` token.

## 📡 Endpoints

### Customers — `/customers`
| Method | Route          | Auth   | Description                       |
| ------ | -------------- | ------ | --------------------------------- |
| POST   | `/`            | —      | Create a customer (rate limited)  |
| POST   | `/login`       | —      | Log in, returns a JWT token       |
| GET    | `/my-tickets`  | Bearer | The logged-in customer's tickets  |
| GET    | `/`            | —      | All customers (paginated)         |
| GET    | `/<id>`        | —      | One customer                      |
| PUT    | `/`            | Bearer | Update the logged-in customer     |
| DELETE | `/`            | Bearer | Delete the logged-in customer     |

Pagination: `GET /customers/?page=1&per_page=10`

### Mechanics — `/mechanics`
| Method | Route       | Description                                  |
| ------ | ----------- | -------------------------------------------- |
| POST   | `/`         | Create a mechanic                            |
| GET    | `/`         | All mechanics (cached 30s)                   |
| GET    | `/popular`  | Mechanics ordered by most tickets worked     |
| PUT    | `/<id>`     | Update a mechanic                            |
| DELETE | `/<id>`     | Delete a mechanic                            |

### Service Tickets — `/service-tickets`
| Method | Route                                        | Description                       |
| ------ | -------------------------------------------- | --------------------------------- |
| POST   | `/`                                          | Create a service ticket           |
| GET    | `/`                                          | All service tickets               |
| PUT    | `/<ticket_id>/edit`                          | Add/remove mechanics (add_ids, remove_ids) |
| PUT    | `/<ticket_id>/assign-mechanic/<mechanic_id>` | Assign one mechanic               |
| PUT    | `/<ticket_id>/remove-mechanic/<mechanic_id>` | Remove one mechanic               |
| PUT    | `/<ticket_id>/add-part/<inventory_id>`       | Add a part to the ticket          |

### Inventory — `/inventory`
| Method | Route     | Description        |
| ------ | --------- | ------------------ |
| POST   | `/`       | Create a part      |
| GET    | `/`       | All parts          |
| GET    | `/<id>`   | One part           |
| PUT    | `/<id>`   | Update a part      |
| DELETE | `/<id>`   | Delete a part      |

## 🔑 How token auth works

1. **Create a customer** (`POST /customers/`) with a `password`.
2. **Log in** (`POST /customers/login`) with `email` + `password` → you get a `token`.
3. For protected routes, send the token in the header:
   `Authorization: Bearer <token>`

In Postman, paste the token into the collection variable **`token`** after logging in —
the protected requests are already set to use it.

## 🧪 Postman

Import `mechanic_shop_api.postman_collection.json`. Suggested flow:
1. Create Customer → Login (copy the token into the `token` variable).
2. Create a Mechanic, a Service Ticket, and an Inventory part.
3. Call My Tickets (with the token), Edit Ticket Mechanics, Add Part To Ticket.
4. Try Most Popular Mechanics and the paginated Get All Customers.
