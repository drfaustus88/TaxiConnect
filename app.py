from flask import Flask, jsonify, render_template, request
from database import get_connection, init_db

app = Flask(__name__)
init_db()

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "app": "TaxiConnect SA"})

@app.get("/api/routes")
def find_routes():
    origin = request.args.get("from", "").strip()
    destination = request.args.get("to", "").strip()
    if not origin or not destination:
        return jsonify({"error": "Enter both your starting point and destination."}), 400
    if len(origin) > 100 or len(destination) > 100:
        return jsonify({"error": "Location names must be 100 characters or fewer."}), 400

    with get_connection() as db:
        rows = db.execute("""
            SELECT r.id, r.origin, r.destination, r.transfer_point, r.notes,
                   r.estimated_fare_cents, r.fare_updated_at, r.verification_status,
                   t.name AS boarding_rank, t.area AS boarding_area, t.address AS boarding_address
            FROM routes r LEFT JOIN taxi_ranks t ON t.id = r.boarding_rank_id
            WHERE lower(r.origin) = lower(?) AND lower(r.destination) = lower(?)
            ORDER BY CASE r.verification_status WHEN 'verified' THEN 0
                     WHEN 'community_reported' THEN 1 ELSE 2 END, r.id
        """, (origin, destination)).fetchall()

    routes = []
    for row in rows:
        item = dict(row)
        cents = item.pop("estimated_fare_cents")
        item["estimated_fare"] = round(cents / 100, 2) if cents is not None else None
        routes.append(item)
    return jsonify({
        "from": origin, "to": destination, "count": len(routes), "routes": routes,
        "message": None if routes else "No route is listed yet. Local route information is still being collected and verified."
    })

if __name__ == "__main__":
    app.run(debug=True)
