from app import app
import controller
if __name__ == '__main__':
    app.run(debug=True, port=8081, host='0.0.0.0')