use imagenes_dispositivos_multimedia

db.imagenes.insertMany([
    {
        dispositivo_id: 1,
        nombre_archivo: "tv55_frontal.jpg",
        url: "/static/img/tv55_frontal.jpg",
        descripcion: "Vista frontal del Smart TV 55 pulgadas",
        fecha_subida: new Date()
    },
    {
        dispositivo_id: 1,
        nombre_archivo: "tv55_lateral.jpg",
        url: "/static/img/tv55_lateral.jpg",
        descripcion: "Vista lateral del Smart TV 55 pulgadas",
        fecha_subida: new Date()
    },
    {
        dispositivo_id: 2,
        nombre_archivo: "parlante_jbl.jpg",
        url: "/static/img/parlante_jbl.jpg",
        descripcion: "Parlante Bluetooth JBL color negro",
        fecha_subida: new Date()
    },
    {
        dispositivo_id: 3,
        nombre_archivo: "laptop_asus.jpg",
        url: "/static/img/laptop_asus.jpg",
        descripcion: "Laptop Gamer Asus RGB encendida",
        fecha_subida: new Date()
    }
])