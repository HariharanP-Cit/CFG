function previewImage(event) {
    var reader = new FileReader();
    reader.onload = function(){
        var output = document.getElementById('imagePreview');
        var container = document.getElementById('imagePreviewContainer');
        output.src = reader.result;
        container.classList.remove('d-none');
    };
    reader.readAsDataURL(event.target.files[0]);
}

// Fade out flash messages after 5 seconds
document.addEventListener("DOMContentLoaded", function() {
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert-dismissible');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);
});
