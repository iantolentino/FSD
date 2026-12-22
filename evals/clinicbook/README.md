# ClinicBook

Online booking for a physiotherapy clinic. Live since March with about 90 patients. One developer, one server.

    pip install -r requirements.txt
    flask --app app run

Settings come from environment variables: `SECRET_KEY`, `SMS_URL`, `SMS_TOKEN`. The host adds HTTPS and copies the database every night; the last restore test was on November 3.
