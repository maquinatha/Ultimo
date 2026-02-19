import geopandas as gpd
import requests 

def generar_limites(localidad):
    myGeojson = gpd.read_file("loca.geojson")
    resultado = myGeojson[myGeojson["LocNombre"].astype(int) == localidad] 
    x1,y1,x2,y2 = resultado["geometry"].bounds
    return x1,y1,x2,y2



def llamarAPI(localidad):
    url = "https://geoportal.jbb.gov.co/agc/rest/services/JBB/CensoArbol_v0/MapServer/0/query"
    xmin, ymin, xmax, ymax = generar_limites(localidad)
    
    params={
        "where": "1=1",
        "geometry": f"{minx},{miny},{maxx},{maxy}",
        "geometryType": "esriGeometryEnvelope",
        "inSR": 4326,
        "outSR": 4326,
        "spatialRel": "esriSpatialRelIntersects",
        "outFields": "*",
        "returnGeometry": "true",
        "f": "json"
    }

    response = requests.get(url, params = params)

    return response