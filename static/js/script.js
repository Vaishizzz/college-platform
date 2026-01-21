document.addEventListener("DOMContentLoaded", () => {
    // Auto-hide alerts
    document.querySelectorAll(".alert").forEach(a=>{
        setTimeout(()=>{a.remove();},4000);
    });
});

function togglePassword(inputId, toggleId){
    const input = document.getElementById(inputId);
    const toggle = document.getElementById(toggleId);
    if(input.type==="password"){input.type="text"; toggle.innerText="Hide";}
    else{input.type="password"; toggle.innerText="Show";}
}

function validateSignup(){
    const username=document.getElementById("username").value;
    const password=document.getElementById("password").value;
    const role=document.getElementById("role").value;
    if(!username || !password || !role){alert("Fill all fields"); return false;}
    return true;
}

function validateLogin(){
    const username=document.getElementById("username").value;
    const password=document.getElementById("password").value;
    if(!username || !password){alert("Fill all fields"); return false;}
    return true;
}

function confirmLogout(){return confirm("Are you sure you want to logout?");}
