### Deploy via Azure Portal (Alternative)
In the Azure Portal, create a Web App with Publish: Code, Runtime stack: Python 3.12, and Operating System: Linux.

--> Go to Settings > Configuration > General settings and set Startup Command to:

```
gunicorn --bind=0.0.0.0:8000 --workers=2 app:app
```
