
<template>
    <div class="overlay">

        <div class="login-modal">

            <button
                class="close-btn"
                @click="emit('closeLogin')"
            >
                <i class="bi bi-x-lg"></i>
            </button>

            <div class="login-left">

                <h2>Welcome Back!</h2>

                <p>
                    Continue your next adventure with TrekMate.
                </p>

                <img
                    src="../assets/images/070620-014-The-Tetons.jpg"
                    alt="Mountain"
                >

            </div>

            <div class="login-right">

                <h2>Login</h2>

                <form @submit.prevent="loginUser">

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
                        <label>Password</label>

                        <input
                            type="password"
                            placeholder="Enter your password"
                            v-model="password"
                            required
                        >
                    </div>

                    <button
                        type="submit"
                        class="login-btn"
                    >
                        Login
                    </button>

                </form>

                <div class="divider">
                    <span>OR</span>
                </div>

                <p class="register-text">
                    New here?
                    <router-link to="/register">
                        Create Account
                    </router-link>
                </p>

            </div>

        </div>

    </div>
</template>

<script setup>

import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '@/services/api'

const emit = defineEmits(['closeLogin'])

const router = useRouter()

const email = ref('')
const password = ref('')

const loginUser = async () => {

    try {

        const response = await api.post('/login', {
            email: email.value,
            password: password.value
        })

        console.log("Login response:", response.data)

        localStorage.setItem(
            'token',
            response.data.access_token
        )

        const role = response.data.user.role

        localStorage.setItem(
            'role',
            role
        )

        if (role === 'USER') {
            router.push('/user/dashboard')

        } else if (role === 'STAFF') {
            router.push('/staff/dashboard')

        } else if (role === 'ADMIN') {
            router.push('/admin/dashboard')

        } else {
            alert("Invalid user role")
        }

    } catch (error) {

        console.error(error)

        alert(
            error.response?.data?.message ||
            "Login failed"
        )
    }
}

</script>

<style scoped>
.overlay{
    position:fixed;
    inset:0;
    background:rgba(0,0,0,.55);
    backdrop-filter:blur(6px);
    display:flex;
    justify-content:center;
    align-items:center;
    z-index:999;
}

.login-modal{
    width:900px;
    max-width:90%;
    display:grid;
    grid-template-columns:1fr 1fr;
    background:#fff;
    border-radius:20px;
    overflow:hidden;
    position:relative;
    box-shadow:0 20px 60px rgba(0,0,0,.25);
}

.close-btn{
    position:absolute;
    top:18px;
    right:18px;
    width:40px;
    height:40px;
    border:none;
    border-radius:50%;
    background:#edebeb;
    cursor:pointer;
    font-size:18px;
}

.close-btn:hover{
    background:#e5e5e5;
}

.login-left{
    background:linear-gradient(135deg,#2ecc71,#27ae60);
    color:#fff;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    padding:50px;
    text-align:center;
}

.login-left h2{
    font-size:2.3rem;
    margin-bottom:20px;
}

.login-left p{
    line-height:1.8;
    margin-bottom:35px;
}

.login-left img{
    width:260px;
}

.login-right{
    padding:55px;
}

.login-right h2{
    font-size:2rem;
    margin-bottom:30px;
}

.input-group{
    margin-bottom:22px;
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
}

.input-group input:focus{
    border-color:#2ecc71;
}

.forgot{
    display:block;
    text-align:right;
    text-decoration:none;
    color:#2ecc71;
    margin-bottom:25px;
}

.login-btn{
    width:100%;
    padding:14px;
    border:none;
    border-radius:10px;
    background:#2ecc71;
    color:white;
    cursor:pointer;
    font-size:16px;
    transition:.3s;
}

.login-btn:hover{
    background:#28b463;
}

.divider{
    margin:28px 0;
    text-align:center;
    position:relative;
}

.divider span{
    background:#fff;
    padding:0 15px;
    color:#777;
    position:relative;
    z-index:2;
}

.divider::before{
    content:"";
    position:absolute;
    left:0;
    top:50%;
    width:100%;
    height:1px;
    background:#ddd;
}

.google-btn{
    width:100%;
    padding:14px;
    border:1px solid #ddd;
    background:#fff;
    border-radius:10px;
    cursor:pointer;
    font-size:15px;
}

.google-btn i{
    margin-right:8px;
}

.register-text{
    text-align:center;
    margin-top:25px;
}

.register-text a{
    text-decoration:none;
    color:#2ecc71;
    font-weight:600;
}
</style>