# FlaskPro

FlaskPro is a Flask skeleton project that provides a basic structure for building Flask applications. 


## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/BAIGUANGMEI/FlaskPro.git
   ```

2. Pip install the required packages:
   ```bash
   pip install -r requirements.txt
   ```
   
3. Set the configuration in [config.py](config.py) file:
   ```python
   SECRET_KEY = 'YourSecretKeyHere'
   SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://YourUsername:YourPassword@127.0.0.1:3306/YourDatabaseName'
   ```

4. Initialize the database:
   ```bash
    flask db init
    flask db migrate
    flask db upgrade
    ```
   
5. Run the application


   
