import flet as ft 

def main (page:ft.Page):
    page.title = "Prueba1"
    page.window.min_width = 600
    page.window.min_height = 400

#    texto1=ft.Text("Holaaaa")
#    page.add(texto1)

    page.window.maximized = True
    
    #Manejo de estilos 
    estilo_texto1 = ft.TextStyle(
        bgcolor = "#f6e7af", #Color de fondo
        color = "#2856b3", #Color de texto
        weight = ft.FontWeight.BOLD,
        font_family= "Arial",
        size = 25
        )
    
    estilo_texto2 = ft.TextStyle(
        bgcolor= "#a55fa5", #Color de fondo
        color = "#372fb1", #Color del texto
        font_family= "Times New Roman",
        size = 20   
    )
    
    estilo_texto3 = ft.TextStyle(
        bgcolor = "#A164B868", #Color de fondo
        color = "#f6e7af",
        italic= True,
        font_family= "Verdana",
        size = 15
    )
    
    #Crea los componentes 
    #Texto de aplicación de estilos 
    texto1 = ft.Text ("Arriba", style = estilo_texto1)
    texto2 = ft.Text ("Medio", style= estilo_texto2)
    texto3 = ft.Text ("Abajo", style= estilo_texto3)
    page.add(texto1, texto2, texto3)


if __name__ == "__main__":
    ft.run(main)