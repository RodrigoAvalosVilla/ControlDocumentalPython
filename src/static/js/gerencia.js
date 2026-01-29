document.addEventListener('DOMContentLoaded', () => {
    const btnGet = document.getElementById('btnValidaGet');

    btnGet.addEventListener('click', () => {
        validaGet();
    });
});

function validaGet() {
    fetch('/api/valida_get', {
        method: 'GET',
        headers: {'Content-Type': 'application/json'}
    })
    .then(response => response.json())
    .then(data => {
        console.log('Respuesta: ', data)
    })
    .catch(error => {
        console.log('Error: ', error)
    });
}