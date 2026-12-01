# HTTP 통신 및 요청 응답 분석

import requests

def set_url():
    methods = ['GET', 'POST']
    setting_url = {
        "url" : "",
        "method" : "",
        "headers" : {},
        "params" : "",
        "body" : ""
    }
    url = input("URL을 입력하시오 : ")
    setting_url['url'] = url

    while True:
        method = input("Method를 입력하시오 : ") # 우선은 GET과 POST만 염두에 두겠음
        if method.upper() in methods:
            break
        print("입력이 잘못되었습니다\n")

    setting_url['method'] = method.upper()

    while True:
        key = input("Header Key (없다면 exit): ")
        if key.lower() == "exit" or key == "":
            break
        value = input(f"{key}의 값 : ")
        setting_url["headers"][key] = value

    if method.upper() == "GET":
        query = input("query params (? 제외) : ")
        setting_url['params'] = query

    request_body = input("Request Body : ")
    setting_url['body'] = request_body

    return setting_url