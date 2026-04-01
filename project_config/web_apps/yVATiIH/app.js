function predict() {
    var age = document.getElementById("age").value;
    var salary = document.getElementById("salary").value;

    fetch("/predict?age=" + age + "&salary=" + salary)
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").innerHTML = data.result;
    })
    .catch(error => {
        document.getElementById("result").innerHTML = "Error: " + error;
    });
}