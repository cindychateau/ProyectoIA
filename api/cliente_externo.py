import httpx2

if __name__ == "__main__":
    #1. Crear el cliente y que este apunte a mi servidor
    with httpx2.Client(base_url="http://127.0.0.1:8000") as cliente:

        #2. Generar la petición: GET
        peticion_bienvenido = cliente.get("/bienvenido")
        print("GET /bienvenido ->", peticion_bienvenido.status_code, peticion_bienvenido.json())

        #3. Generar la petición: POST
        #pregunta = input("Ingresa tu pregunta.") 
        peticion_consulta = cliente.post("/consultas_v2", json={"pregunta": "¿Cuánto tiempo tengo para la devolucion?"})
        #peticion_consulta = cliente.post("/consultas_v2", json={"pregunta": pregunta})
        print("POST /consultas_v2 (con pregunta) ->", peticion_consulta.status_code, peticion_consulta.json())

        #4. Generar una petición: POST mostrando error
        peticion_consulta_vacia = cliente.post("/consultas_v2", json={"pregunta": ""})
        print("POST /consultas_v2 (sin pregunta) ->", peticion_consulta_vacia.status_code, peticion_consulta_vacia.json())

        #5. Generar una peticion "genérica"
        """
        CASOS = [
            {
                "id": "V-001",
                "descripcion": "ABC123",
                ...
                "metodo": "POST"
            }
        ]
        """
        #cliente.request(metodo, ruta, json=diccionario_json)