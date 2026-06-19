class Config:
    ## Wifi config
    WIFI_NAME = 'WIFI_NAME'
    WIFI_PASS = 'WIFI_PASS'
    
    ## Telegram config
    TOKEN = 'TELEGRAM_TOKEN' # get from telebram bot father
    GROUP_ID = GROUP_ID
    
    ## Pin Config GPIO pins
    Led_pin = 8 # in-Build led of esp32 c3 super mini
    Relay_pin = 10 ## well techenially it is controlling a NPN transister
    Short_detection = 3 #(currently under testing)
    
    ##Time settings
    TimeZone = 5.5 # 5.5 = +5.30 GMT
    
    ## Timings settings
    Telegram_Check_internal = 10 #secondes(currently under testing)
    short_detect_interval = 2 #secondes (currently under testing)
    
    