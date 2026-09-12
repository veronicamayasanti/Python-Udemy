from http.client import responses

import requests
from post_and_comment import comment

def menu_post():
    while True:
        print("===============")
        print("Menu Post")
        print("1. Tampilkan Semua Post")
        print("2. Tampilkan Post berdasarkan ID")
        print("3. Keluar")

        pilihan = int(input("Pilihan: "))
        if pilihan == 1:
            tampilkan_semua_post()
        elif pilihan == 2:
            post_id = int(input("Masukan ID Post: "))
            tampilkan_post_berdasarkan_id(post_id)
            comment.menu_comment(post_id)
        elif pilihan == 3:
            print("=== program post selesai")
            break

def ambil_semua_post():
    response = requests.get("https://jsonplaceholder.typicode.com/posts")

    if response.status_code == 200:
        list = response.json()
        return list
    else:
        print("gagal mengambil data")
        return []

def tampilkan_semua_post():
    list_post = ambil_semua_post()
    for post in list_post:
        print("=================")
        print(f"ID Post: {post['id']}")
        print(f"Title: {post['title']}")

def tampilkan_post_berdasarkan_id(post_id):
    response = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
    if response.status_code == 200:
        data = response.json()
        print("==============")
        print(f"ID Post: {data['id']}")
        print(f"Title: {data['title']}")
        print(f"Body: {data['body']}")
    else:
        print("gagal mengambil data")

