myButton = document.getElementById("btn.enviar")

myButton.addEventListener(
    "click", async function(){

        let mySelection = document.getElementById("localidad");


        let response = await fetch ("http://127.0.0.1:8000/getjson?localidad="+mySelection.value);
        let data = await response.json();

        myResult = document.getElementById("resultado");
        myResult.innerText = data;
    }
)