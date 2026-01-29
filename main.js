function punch(type) {
    const resultDiv = document.getElementById("result");
    resultDiv.innerHTML = "<div class='spinner-border text-primary'></div> Processing...";

    fetch(type === "in" ? "/punch_in" : "/punch_out")
        .then(res => res.json())
        .then(data => {
            resultDiv.innerHTML = `
                <div class="alert ${data.success ? 'alert-success' : 'alert-danger'}">
                    ${data.message}
                </div>
            `;
        })
        .catch(() => {
            resultDiv.innerHTML = "<div class='alert alert-danger'>Error occurred</div>";
        });
}
