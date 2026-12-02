class Config:
    SECRET_KEY ='mandarinassinh'
    DEBUG      =True
    
class DevelopmentConfig(Config):
    MYSQL_HOST   ='localhost'
    MYSQL_USER  ='root'
    MYSQL_PASSWORD  ='mysql'
    MYSQL_DB    ='lumen'
    MAIL_SERVER         ='smtp.gmail.com'
    MAIL_PORT           =587
    MAIL_USE_TLS        =True
    MAIL_USERNAME       ='naomivalentinaruiz341@gmail.com'
    MAIL_PASSWORD       ='ivwnbpwqxrkfxwuf'
    MAIL_DEFAULT_SENDER =('Lumen', 'naomivalentinaruiz341@gmail.com')

config = {
    'development':DevelopmentConfig
}