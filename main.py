from datetime import datetime

import requests

import env


def main():
    # now = datetime.now().strftime("%Y_%m_%d_%H_%M_%S_%f")
    # print("🐍 File: docs-auto/main.py | Line: 4 | main ~ now",now)
    # print("Hello from docs-auto!")

    now = datetime.now().strftime("%Y_%m_%d")

    url = "https://api.github.com/orgs/20206205tech/repos"

    # 1. Khai báo dữ liệu trực tiếp bằng Dictionary của Python
    payload = {"name": f"docs-{now}", "private": False}

    # 2. Khai báo các Headers cần thiết
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {env.PAT}",
        # "X-GitHub-Api-Version": "2022-11-28"  # Nên bổ sung header này theo chuẩn mới của GitHub
    }

    # 3. Gửi request POST
    # Sử dụng 'json=payload' thay vì 'data=payload'
    response = requests.post(url, headers=headers, json=payload)

    # 4. In ra kết quả
    print(f"Mã trạng thái (Status Code): {response.status_code}")

    # Nếu thành công (201 Created), in ra thông tin repo vừa tạo
    if response.status_code == 201:
        print("Tạo repository thành công!")
        print(response.json())
    else:
        print("Có lỗi xảy ra:")
        print(response.text)


if __name__ == "__main__":
    main()
