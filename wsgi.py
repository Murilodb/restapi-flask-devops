from applications import create_app
import os

if os.environ.get('FLASK_ENV') == 'development':
    app = create_app('config.DevConfig')

elif os.environ.get('FLASK_ENV') == 'testing':
    app = create_app('config.MockConfig')

else:
    app = create_app('config.ProdConfig')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)),
            debug=os.environ.get('FLASK_ENV') == 'development')
