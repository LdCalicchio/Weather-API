# Weather API Wrapper

This project is a Python Flask API that serves as a wrapper for the [Visual Crossing Weather API](https://www.visualcrossing.com/). It simplifies the process of retrieving weather forecasts and historical data for specific locations and dates.

You can find the original project idea here: https://roadmap.sh/projects/weather-api-wrapper-service

## Features

*   **Rate Limiting:** Implemented using `flask-limiter` to prevent abuse and manage request traffic.
*   **Caching:** Integrated `redis` and `flask-caching` to cache weather data, reducing external API calls and improving response times.

## Credits

Weather data is provided by the **Visual Crossing Weather API**. You will need a valid API key from their service to use this application.

## Installation

1. **Prerequisites**: Ensure you have Python installed on your machine. You will also need a running **Redis** server.

2. **Install Dependencies**:
   Run the following command to install the required libraries listed in `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Configuration**:
   Create a `.env` file in the root directory of the project to store your API key securely.
   
   **File:** `.env`
   ```env
   VC_API_KEY=your_visual_crossing_api_key_here
   REDIS_URL=redis://localhost:6379/0
   ```

## Usage

### Running the Application

To start the Flask server, run the following command in your terminal:

```bash
flask run
```

By default, the application will run on `http://127.0.0.1:5000`.

### URL Structure

The API exposes endpoints under the path `/wheater_api/`. The `location` is mandatory, while dates are optional.

**1. Get Forecast by Location**
Retrieves the weather forecast for the specified location.
*   **Pattern:** `/wheater_api/<location>`
*   **Example:** `http://127.0.0.1:5000/wheater_api/London`

**2. Get Weather for a Specific Date**
Retrieves weather data for a specific location on a specific date.
*   **Pattern:** `/wheater_api/<location>/<date>`
*   **Format:** Date should be in `YYYY-MM-DD` format.
*   **Example:** `http://127.0.0.1:5000/wheater_api/London/2023-10-25`

**3. Get Weather for a Date Range**
Retrieves weather data for a specific location between two dates.
*   **Pattern:** `/wheater_api/<location>/<start_date>/<end_date>`
*   **Format:** Dates should be in `YYYY-MM-DD` format.
*   **Example:** `http://127.0.0.1:5000/wheater_api/London/2023-10-01/2023-10-07`

**Note:** The API is configured to return results in **metric** units and in **Portuguese**.
