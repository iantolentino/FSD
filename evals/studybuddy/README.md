# StudyBuddy

An AI tutor for high school students. In open beta since October, about 200 students, two of us working on it. Students can ask about their own quiz scores.

Runs on one small server behind HTTPS. Set `MODEL_URL`, `MODEL_KEY` and `DATABASE_URL`. Login is handled by the proxy, which verifies the student and sets `x-student-id`; the app only accepts connections from that proxy (firewall rule).
