<template>
    <div class="register-container">
        <div class="register-card">

            <div class="register-left">
                <h2>Join the Adventure!</h2>

                <p>
                    Create your TrekMate account and explore India's most
                    breathtaking trekking destinations with expert guides.
                </p>

                <img
                    src="../assets/images/070620-014-The-Tetons.jpg"
                    alt="Mountain"
                >
            </div>

            <div class="register-right">

                <h2>Create Account</h2>

                <form @submit.prevent="registerUser">
                    <div class="input-group">
                        <label>username</label>
                        <input
                            type="text"
                            placeholder="Enter your username"
                            v-model="username"
                            required
                        >
                    </div>

                    <div class="input-group">
                        <label>Email</label>
                        <input
                            type="email"
                            placeholder="Enter your email"
                            v-model="email"
                            required
                        >
                    </div>

                    <div class="input-group">
                        <label>Phone Number</label>
                        <input
                            type="tel"
                            placeholder="Enter your phone number"
                            v-model="phone"
                            required
                        >
                    </div>

                    <div class="input-group">
                        <label>Password</label>
                        <input
                            type="password"
                            placeholder="Create a password"
                            v-model="password"
                            required
                        >
                    </div>

                    <div class="input-group">
                        <label>Confirm Password</label>
                        <input
                            type="password"
                            placeholder="Confirm password"
                            v-model="confirmPassword"
                            required
                        >
                    </div>

                    <button
                        type="submit"
                        class="register-btn"
                    >
                        Create Account
                    </button>

                </form>

                <p class="login-text">
                    Already have an account?
                    <button type="button" @click="showLogin=true">Login</button>
                </p>

            </div>

        </div>
    </div>
    <LoginPage v-if="showLogin" @closeLogin="showLogin=false"/>
</template>

<script setup>
import LoginPage from './LoginPage.vue';
import {ref} from 'vue';
import api from '@/services/api.js'
const showLogin=ref(false);
const username = ref('')
const email = ref('')
const password= ref('')
const phone = ref('')
const confirmPassword = ref('')

const registerUser = async () => {
    if(password.value != confirmPassword.value){
        alert("Passwords dont mathc")
        return
    }
    try{
        const response = await api.post('/register',{
            username:username.value,
            email:email.value,
            phone:phone.value,
            password:password.value
        })
        alert(response.data.message || "Registration Successful")
        username.value='',
        email.value='',
        phone.value='',
        password.value='',
        confirmPassword.value='',
        showLogin.value=true
    }catch (error) {
        console.error(error)
        alert(
            error.response?.data?.message ||
            "Registration failed"
        )
    }
}

</script>

<style scoped>

.register-container{
    min-height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    background:#f4f6f9;
    padding:40px;
}

.register-card{
    width:1000px;
    max-width:95%;
    display:grid;
    grid-template-columns:1fr 1fr;
    background:#fff;
    border-radius:20px;
    overflow:hidden;
    box-shadow:0 20px 60px rgba(0,0,0,.18);
}

.register-left{
    background:linear-gradient(135deg,#2ecc71,#27ae60);
    color:white;
    padding:60px;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    text-align:center;
}

.register-left h2{
    font-size:2.4rem;
    margin-bottom:20px;
}

.register-left p{
    line-height:1.8;
    margin-bottom:40px;
}

.register-left img{
    width:280px;
    border-radius:12px;
}

.register-right{
    padding:50px;
}

.register-right h2{
    font-size:2rem;
    margin-bottom:30px;
}

.input-group{
    margin-bottom:18px;
}

.input-group label{
    display:block;
    margin-bottom:8px;
    font-weight:600;
}

.input-group input{
    width:100%;
    padding:14px 16px;
    border:1px solid #ddd;
    border-radius:10px;
    outline:none;
    transition:.3s;
    font-size:15px;
}

.input-group input:focus{
    border-color:#2ecc71;
    box-shadow:0 0 8px rgba(46,204,113,.25);
}

.register-btn{
    width:100%;
    padding:15px;
    margin-top:15px;
    border:none;
    border-radius:10px;
    background:#2ecc71;
    color:white;
    cursor:pointer;
    font-size:16px;
    transition:.3s;
}

.register-btn:hover{
    background:#28b463;
}

.login-text{
    margin-top:25px;
    text-align:center;
    font-size:15px;
    color:#555;
}

.login-text button{
    background:none;
    border:none;
    padding:0;
    margin-left:5px;

    color:#2ecc71;
    font-size:15px;
    font-weight:600;

    cursor:pointer;
    transition:color .3s;
}

.login-text button:hover{
    color:#27ae60;
    text-decoration:underline;
}
@media(max-width:900px){

    .register-card{
        grid-template-columns:1fr;
    }

    .register-left{
        display:none;
    }

    .register-right{
        padding:35px;
    }

}

</style>