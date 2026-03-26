
function submitForm(){
    var fname = document.myLoginForm.funame;
    var lname = document.myLoginForm.lname;
    var my_age = document.myLoginForm.Age;
    var password = document.myLoginForm.myPwd;
    var my_number = document.myLoginForm.Phnum;
    var fileInput = document.myLoginForm.image;

    if(fname.value == "" ) {
        alert( "Please provide your name!!!" )
        return false;
    }

    if(fname.value.length < 3 ) {
        alert( "The name length should be minimum 3 characters!!!" )
        return false;
    }

    if(my_age.value === ''){
        alert('Please Enter Your Age...')
        return false;
    }
     
    if (my_age.value > 100){
        alert('The age limit was in between upto 100years!!!')
        return false;
    }
    
    if(my_number.value.toString().length != 10){
        alert("Please Enter Valid Phone Number!!!")
        return false;
    }

    if (password.value.length < 6) {
        alert("Password length must be at least 6 characters")
        return false;
    }

    if(password.length > 25) {  
        alert("**Password length must not exceed 25 characters");  
        return false;  
    }

    let pwd_upper = (/[A-Z]/.test(password.value));
    if (pwd_upper == false){
        alert("Password must contain at least 1 Uppercase letter!!!");
        return false;
    }

    let pwd_lower = (/[a-z]/.test(password.value));
    if(pwd_lower == false){
        alert("Password must contain at least 1 Lowercase letter!!!");
        return false;
    }

    let pwd_number = (/\d/.test(password.value));
    if(pwd_number == false){
        alert("Password must contain at least one Number!!!");
        return false;
    }
    
    var format = /(?=.?[#?<>!@$%^&-])/;
    var pwd_spc_char = format.test(password.value);
    if( pwd_spc_char == false){
        alert("Password must contain at least 1 special Character!!!");
       return false;
    }
    
    var filePath = fileInput.value;
    // Allowing file type
    

    return true;
}
