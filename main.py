import flet as ft
import database
from models import Seal

def main(page: ft.Page):
    # Configuración de la página para móvil
    page.title = "Seal Wikipedia"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    # Resolución móvil
    page.window.width = 400
    page.window.height = 900
    page.window.min_width = 400
    page.window.min_height = 600
    # Inicializar base de datos
    database.init_db()

    # Estado de la aplicación
    current_search = ""
    selected_tab = 0 

    def route_change(route):
        page.views.clear()
        
        # VISTA PRINCIPAL (HOME & ADD)
        if page.route == "/":
            
            def on_nav_change(e):
                nonlocal selected_tab
                selected_tab = e.control.selected_index
                # Refresh the view to show the new content
                route_change(page.route)
                page.update()

            def handle_search(e):
                nonlocal current_search
                current_search = e.control.value
                refresh_seal_grid()

            grid_view = ft.GridView(
                expand=1,
                runs_count=2,
                max_extent=200, # Approx width of each card
                child_aspect_ratio=0.7, # Height/Width ratio
                spacing=15,
                run_spacing=15,
            )

            def refresh_seal_grid():
                grid_view.controls.clear()
                seals = database.get_seals(current_search)
                
                if not seals:
                    grid_view.controls.append(
                        ft.Container(
                            content=ft.Text("No se encontraron focas 🦭", size=16, color=ft.Colors.GREY_400),
                            alignment=ft.alignment.center,
                            padding=20
                        )
                    )
                else:
                    for seal in seals:
                        grid_view.controls.append(create_seal_card(seal))
                page.update()

            def create_seal_card(seal):
                def on_card_click(e):
                    page.go(f"/seal/{seal.id}")
                
                return ft.Container(
                    content=ft.Card(
                        content=ft.Container(
                            content=ft.Column([
                                ft.Image(
                                    src=seal.image_url,
                                    height=180,
                                    width=float("inf"),
                                    fit=ft.ImageFit.COVER,
                                    border_radius=ft.border_radius.only(top_left=10, top_right=10)
                                ),
                                ft.Container(expand=True),
                                ft.Container(
                                    content=ft.Column([
                                        ft.Text(seal.name, weight=ft.FontWeight.BOLD, size=14, no_wrap=True, overflow=ft.TextOverflow.ELLIPSIS),
                                        ft.Text(seal.seal_type, size=11, italic=True, color=ft.Colors.GREY_400, no_wrap=True, overflow=ft.TextOverflow.ELLIPSIS),
                                    ],spacing=2 ),
                                    padding=ft.padding.all(10)
                                )
                            ], spacing=0),
                            padding=0,
                            bgcolor="#124559",
                            border_radius=10
                        ),
                        elevation=5
                    ),
                    on_click=on_card_click
                )

            def get_add_form():
                name_ref = ft.Ref[ft.TextField]()
                type_ref = ft.Ref[ft.TextField]()
                location_ref = ft.Ref[ft.TextField]()
                diet_ref = ft.Ref[ft.TextField]()
                desc_ref = ft.Ref[ft.TextField]()
                facts_ref = ft.Ref[ft.TextField]()
                img_ref = ft.Ref[ft.TextField]()
                dist_ref = ft.Ref[ft.TextField]()

                def save_seal(e):
                    if not name_ref.current.value:
                        page.snack_bar = ft.SnackBar(ft.Text("El nombre es obligatorio"))
                        page.snack_bar.open = True
                        page.update()
                        return

                    new_seal = Seal(
                        name=name_ref.current.value,
                        seal_type=type_ref.current.value,
                        location=location_ref.current.value,
                        diet=diet_ref.current.value,
                        description=desc_ref.current.value,
                        fun_facts=facts_ref.current.value,
                        image_url=img_ref.current.value or "https://via.placeholder.com/300?text=No+Image",
                        distribution_map_url=dist_ref.current.value or "https://via.placeholder.com/300?text=No+Map"
                    )
                    database.add_seal(new_seal)
                    page.snack_bar = ft.SnackBar(ft.Text("¡Foca agregada con éxito!"))
                    page.snack_bar.open = True
                    # Go back to home list
                    nonlocal selected_tab
                    selected_tab = 0
                    route_change(page.route)
                    page.update()

                return ft.Container(
                    content=ft.Column([
                        ft.Text("Agregar Nueva Foca", size=24, weight=ft.FontWeight.BOLD),
                        ft.TextField(ref=name_ref, label="Nombre", border_radius=10),
                        ft.TextField(ref=type_ref, label="Tipo (Científico)", border_radius=10),
                        ft.TextField(ref=location_ref, label="Ubicación", border_radius=10),
                        ft.TextField(ref=diet_ref, label="Alimentación", border_radius=10),
                        ft.TextField(ref=desc_ref, label="Descripción", multiline=True, min_lines=2, border_radius=10),
                        ft.TextField(ref=facts_ref, label="Dato Curioso", multiline=True, border_radius=10),
                        ft.TextField(ref=img_ref, label="URL de Imagen", border_radius=10),
                        ft.TextField(ref=dist_ref, label="URL de Mapa de Distribución", border_radius=10),
                        ft.Container(height=10),
                        ft.ElevatedButton("Guardar Foca", on_click=save_seal, bgcolor=ft.Colors.BLUE_600, color=ft.Colors.WHITE, height=50, width=200)
                    ], scroll=ft.ScrollMode.AUTO, spacing=15),
                    padding=20,
                    expand=True
                )

            content = None
            if selected_tab == 0:
                # Search bar only on Home tab
                search_field = ft.TextField(
                    label="Buscar foca...", 
                    on_change=handle_search,
                    prefix_icon=ft.Icons.SEARCH,
                    border_radius=30,
                    bgcolor="#124559",
                    value=current_search
                )
                refresh_seal_grid()
                content = ft.Column([
                    ft.Container(search_field, padding=ft.padding.all(12)),
                    grid_view
                ], expand=True)
            else:
                content = get_add_form()

            page.views.append(
                ft.View(
                    "/",
                    [
                        ft.SafeArea(
                            content=content,
                            expand=True,
                        )
                    ],
                    navigation_bar=ft.NavigationBar(
                        destinations=[
                            ft.NavigationBarDestination(icon=ft.Icons.HOME, 
                                                        label="Inicio",),
                            ft.NavigationBarDestination(icon=ft.Icons.ADD_CIRCLE_OUTLINE, label="Agregar Datos"),
                        ],
                        indicator_color="#598392",
                        selected_index=selected_tab,
                        on_change=on_nav_change,
                        height=70,
                        bgcolor="#124559"
                        
                    ),
                    padding=0 
                )
            )

        # VISTA DETALLE
        elif page.route.startswith("/seal/"):
            try:
                seal_id = int(page.route.split("/")[-1])
                seal = database.get_seal_by_id(seal_id)
                
                if seal:
                    page.views.append(
                        ft.View(
                            f"/seal/{seal_id}",
                            [
                                ft.AppBar(
                                    title=ft.Text(""), 
                                    bgcolor="#124559",
                                    leading=ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: page.go("/"))
                                ),
                                ft.Container(
                                    content=ft.Column([
                                        ft.Image(
                                            src=seal.image_url, 
                                            width=float("inf"), # Full width image
                                            height=400, 
                                            fit=ft.ImageFit.COVER
                                        ),
                                    ], spacing=0),
                                    padding=0,
                                    expand=False
                                ),
                                ft.Container(
                                    content=ft.Column([
                                        ft.Text(seal.name, size=24, weight=ft.FontWeight.BOLD),
                                        ft.Text(seal.seal_type, size=20, weight=ft.FontWeight.BOLD, italic=True, color=ft.Colors.BLUE_200),
                                        ft.Divider(),
                                        ft.Row([
                                            ft.Icon(ft.Icons.LOCATION_ON, color=ft.Colors.RED_400),
                                            ft.Text(f"Ubicación: {seal.location}", size=16),
                                        ]),
                                        ft.Row([
                                            ft.Icon(ft.Icons.RESTAURANT, color=ft.Colors.ORANGE_400),
                                            ft.Text(f"Dieta: {seal.diet}", size=16),
                                        ]),
                                        ft.Divider(),
                                        ft.Text("Descripción", size=18, weight=ft.FontWeight.BOLD),
                                        ft.Text(seal.description, size=16),
                                        ft.Container(height=10),
                                        ft.Text("Distribución", size=18, weight=ft.FontWeight.BOLD),
                                        ft.Image(
                                            src=seal.distribution_map_url or "https://via.placeholder.com/400x250?text=Sin+Mapa",
                                            width=float("inf"),
                                            height=250,
                                            fit=ft.ImageFit.COVER,
                                        ),
                                        ft.Container(height=10),
                                        ft.Container(
                                            content=ft.Column([
                                                ft.Row([ft.Icon(ft.Icons.LIGHTBULB, color=ft.Colors.YELLOW_400), ft.Text("Dato Curioso", weight=ft.FontWeight.BOLD)]),
                                                ft.Text(seal.fun_facts, italic=True)
                                            ]),
                                            bgcolor=ft.Colors.WHITE10,
                                            padding=15,
                                            border_radius=10,
                                            margin=15
                                        )
                                    ], scroll=ft.ScrollMode.AUTO),
                                    padding=15,
                                    expand=True
                                )
                            ],
                            padding=0
                        )
                    )
            except Exception as e:
                print(f"Error loading details: {e}")

        page.update()

    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go(page.route)

if __name__ == "__main__":
    ft.app(target=main)
