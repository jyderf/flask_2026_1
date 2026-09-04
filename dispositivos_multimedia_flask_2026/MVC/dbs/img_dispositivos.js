use('dispositivos_multimedia') 

db.imagenes.deleteMany({});

db.imagenes.insertMany([
    {
        dispositivo_id: 1,
        nombre_archivo: "tv55_frontal.jpg",
        url: "https://images.samsung.com/is/image/samsung/p6pim/co/qn55q7faakxzl/gallery/co-qled-q7-qn55q7faakxzl-545471365?$Q90_1248_936_F_PNG$",
        descripcion: "Vista frontal del Smart TV 55 pulgadas",
        fecha_subida: new Date()
    },
    {
        dispositivo_id: 1,
        nombre_archivo: "tv55_lateral.jpg",
        url: "https://http2.mlstatic.com/D_NQ_NP_703377-MLA52432571670_112022-O.webp",
        descripcion: "Vista lateral del Smart TV 55 pulgadas",
        fecha_subida: new Date()
    },
    {
        dispositivo_id: 2,
        nombre_archivo: "parlante_jbl.jpg",
        url: "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSPhb9FYCzsb3j_GQr_aNUCMylAAQAXDmFFbw&s",
        descripcion: "Parlante Bluetooth JBL color negro",
        fecha_subida: new Date()
    },
    {
        dispositivo_id: 3,
        nombre_archivo: "laptop_asus.jpg",
        url: "https://http2.mlstatic.com/D_Q_NP_970667-MLU76255648359_052024-O.webp",
        descripcion: "Laptop Gamer Asus RGB encendida",
        fecha_subida: new Date()
    }
]);


use('dispositivos_multimedia') 

db.imagenes.find();