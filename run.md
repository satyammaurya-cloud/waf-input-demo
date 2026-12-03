### Deploy via Azure Portal (Alternative)
In the Azure Portal, create a Web App with Publish: Code, Runtime stack: Python 3.12, and Operating System: Linux.

--> Go to Settings > Configuration > General settings and set Startup Command to:

```
gunicorn --bind=0.0.0.0:8000 --workers=2 app:app
```

<img width="1408" height="768" alt="image" src="https://github.com/user-attachments/assets/d0187a35-aafe-475e-b13c-bba0178337f8" />

