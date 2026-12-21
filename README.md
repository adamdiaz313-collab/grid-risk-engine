# Grid Risk Engine

[Interactive prototype](https://grid-risk-engine.vercel.app) · [Outage data pipeline](https://github.com/adamdiaz313-collab/grid-risk-engine-v2)

Enter a location to explore how weather and a demand assumption affect a risk estimate. The React interface calls a hosted FastAPI service that uses Open-Meteo for geocoding and weather.

## Interpret the result

Check the **Model source** field. The API returns `trained Random Forest model` when inference succeeds and `formula fallback` when the model is missing or prediction fails. The fallback is a heuristic score. The percentage display does not establish calibration. This prototype has no published out-of-sample accuracy estimate.

## Run an offline check

Use Python 3.12 in a fresh virtual environment. From the repository root run

```sh
cd "Backend - Copy"
python -m pip install -r requirements.txt
python -m pytest -q test_fallback.py
```

The [test](Backend%20-%20Copy/test_fallback.py) isolates the model path, supplies synthetic location and weather data, and blocks HTTP calls. It checks that the API labels the fallback, flags the simulated storm and returns a bounded value.

## Explore the API

From the same directory run `python -m uvicorn main:app --reload`. Open [the local API documentation](http://127.0.0.1:8000/docs). Check `GET /` for model availability. Try `POST /predict` with the following JSON when external weather services are available.

```json
{"location_query":"New York","peak_demand_mw":54000}
```

The default model path is `outage_model.pkl`. The trained artifact and its original training environment are outside this repository. Leave `MODEL_URL` unset for the model-free example. Only load trusted, compatible model artifacts.

## Frontend

In a second terminal at the repository root with Node.js 22 and npm installed, run

```sh
cd "Frontend - Copy"
npm ci
npm run dev
```

The [frontend](Frontend%20-%20Copy/src/App.jsx) targets the hosted API even when running locally. Use the local API documentation to exercise a local backend directly. The hosted service may take time to respond.
