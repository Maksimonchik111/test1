import flet as ft
from datetime import datetime

# 1 задание
# def main(page: ft.Page):
#     page.title = "Сохранение истории имен в файл"
#     text_hello = ft.Text("Hello ", size=20)
#     history_view = ft.Text(value="")
#     try:
#         with open('history.txt', 'r', encoding='utf-8') as f:
#             history_view.value = f.read()
#     except:
#         history_view.value = ""

#     def text_name(e):
        
#         name = text_input.value.strip()
#         if name:
#             with open('history.txt', 'a', encoding='utf-8') as f:
#                 f.write(f"{name}\n")
#             text_hello.value = f"Hello, {text_input.value}"
#             text_hello.color = ft.Colors.GREEN_900
#             text_input.value = ""
#             history_view.value += f'{name} \n'

#         else:
#             text_hello.value = "Введите имя пожалуйста!!!"
#             text_hello.color = ft.Colors.RED_900   
    
#     text_input = ft.TextField(label="Введите свое имя", on_submit=text_name, expand=True)
    
#     text_button = ft.ElevatedButton("Send", on_click=text_name)

#     main_object = ft.Row([text_input, text_button])


#     page.add(text_hello, main_object, history_view)

    
# ft.app(target=main)


# 2 задание
# def main(page: ft.Page):
#     page.title = "Добавление  'любимых имен' "
#     page.vertical_alignment = ft.MainAxisAlignment.CENTER
#     page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
#     text_hello = ft.Text("Hello ", size=20)

#     greeting_history = []
#     favorite_names = []

#     show_history = ft.Text("История заполения: ")
#     show_favorite = ft.Text("Любимые имена: ")
#     def text_name(e):
        
#         name = text_input.value.strip()
#         if name:
#             text_hello.value = f"Hello, {text_input.value}"
#             text_hello.color = ft.Colors.GREEN_900
#             text_input.value = ""
#             greeting_history.append(name)
#             show_history.value = f'История заполнения - \n' + ", \n".join(greeting_history)

#         else:
#             text_hello.value = "Введите имя пожалуйста!!!"
#             text_hello.color = ft.Colors.RED_900

#     def add_favorite(e):
#         try:
#             last_name = greeting_history[-1]
#             if last_name not in favorite_names:
#                 favorite_names.append(greeting_history[-1])
#                 show_favorite.value = f' Любимые имена: \n' + ", \n".join(favorite_names)
#         except IndexError:
#             pass
        
    
#     text_input = ft.TextField(label="Введите свое имя", on_submit=text_name, expand=True)
    
#     text_button = ft.ElevatedButton("Send", on_click=text_name)

#     fav_button = ft.IconButton(icon=ft.Icons.FAVORITE,icon_color=ft.Colors.RED, on_click=add_favorite)

#     main_object = ft.Row([text_input, text_button])

#     history_row = ft.Row([show_history, fav_button, show_favorite])

#     page.add(text_hello, main_object, history_row)

    
# ft.app(target=main)

# 3 задание
# def main(page: ft.Page):
#     page.title = "Фильтрация по времени"
#     page.vertical_alignment = ft.MainAxisAlignment.CENTER
#     page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
#     text_hello = ft.Text("Hello ", size=20)

#     greeting_history = []
#     morning_greeting = []
#     evening_greeting = []

#     show_history = ft.Text("История заполения: ")
#     def text_name(e):
        
#         name = text_input.value.strip()
#         if name:
#             current_hour = datetime.now().hour
#             text_hello.value = f"Hello, {text_input.value}"
#             text_hello.color = ft.Colors.GREEN_900
#             text_input.value = ""
#             greeting_history.append(f'Имя: {name}, время: {current_hour}' )
#             show_history.value = f'История заполнения - \n' + ", \n".join(greeting_history)

#             if current_hour > 12:
#                 evening_greeting.append(f'Имя: {name}, время {current_hour}')
#             else:
#                 morning_greeting.append(f'Имя: {name}, время {current_hour}')

#         else:
#             text_hello.value = "Введите имя пожалуйста!!!"
#             text_hello.color = ft.Colors.RED_900
        
        

#     def show_morning(e):
#         show_history.value = f'Дневные записи: \n' + '\n'.join(morning_greeting) 
    
#     def show_evening(e):
#         show_history.value = f'Вечерние записи: \n' + '\n'.join(evening_greeting)
        

        
    
#     text_input = ft.TextField(label="Введите свое имя", on_submit=text_name, expand=True)
    
#     text_button = ft.ElevatedButton("Send", on_click=text_name)

#     main_object = ft.Row([text_input, text_button])

#     morning_button = ft.TextButton(content="Показать дневные записи", icon=ft.Icons.SUNNY, on_click=show_morning)

#     evening_button = ft.TextButton(content="Показать вечерние записи",icon=ft.Icons.NIGHTLIGHT_ROUND, on_click=show_evening)

#     filter_buttons = ft.Row([morning_button, evening_button])


#     page.add(text_hello, main_object, show_history, filter_buttons)

# ft.app(target=main)


# 4 задание
# def main(page: ft.Page):
#     page.title = "Вывод пяти последних имён"
#     page.vertical_alignment = ft.MainAxisAlignment.CENTER
#     page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
#     text_hello = ft.Text("Hello ", size=20)

#     greeting_history = []

#     show_history = ft.Text("История заполения: ")


#     def text_name(e):
        
#         name = text_input.value.strip()
#         if name:
#             text_hello.value = f"Hello, {text_input.value}"
#             text_hello.color = ft.Colors.GREEN_900
#             text_input.value = ""
#             greeting_history.append(f'Имя: {name}')
#             show_history.value = f'История заполнения - \n' + ", \n".join(greeting_history[-5:])

#             if len(greeting_history) > 5:
#                 greeting_history.pop(0)
#         else:
#             text_hello.value = "Введите имя пожалуйста!!!"
#             text_hello.color = ft.Colors.RED_900

#     text_input = ft.TextField(label="Введите свое имя", on_submit=text_name, expand=True)
    
#     text_button = ft.ElevatedButton("Send", on_click=text_name)

#     main_object = ft.Row([text_input, text_button])

#     page.add(text_hello, main_object, show_history)

# ft.app(target=main)
