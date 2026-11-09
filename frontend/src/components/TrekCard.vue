<template>
    <div class="trek-card">
        <div class="image-container">
            <img src="../assets/images/070620-014-The-Tetons.jpg" alt="Trek">
            <span class="difficulty">{{ trek.difficulty }}</span>
        </div>
        <div class="card-content">
            <h3>{{ trek.name }}</h3>
    
            <p class="location"><i class="bi bi-geo-alt-fill"></i>{{ trek.location }} </p>
    
            <div class="details">
                <span>
                    <i class="bi bi-calendar3"></i>
                    {{ trek.duration }}
                </span>
                <span>
                    <i class="bi bi-people"></i>
                    {{ trek.available_slots }}
                </span>
            </div>
    
            <div class="bottom-row">
                <div class="price">
                    ₹{{ trek.price }}
                </div>
            </div>
            <button class="view-btn" @click="viewDetails(trek.id)">
                View Details
            </button>
        </div>
    </div>
</template>

<script setup>
import { useRouter } from 'vue-router';
defineProps({
    trek:{
        type:Object,
        required:true
    }
})
const router=useRouter()
const viewDetails=(trekId) => {
    router.push(`/user/treks/${trekId}`)
}

</script>

<style scoped>

.trek-card{
    background:#fff;
    border-radius:18px;
    overflow:hidden;
    box-shadow:0 10px 30px rgba(0,0,0,.08);
    transition:.35s;
}

.trek-card:hover{
    transform:translateY(-8px);
    box-shadow:0 18px 40px rgba(0,0,0,.15);
}

.image-container{
    position:relative;
    overflow:hidden;
}

.image-container img{
    width:100%;
    height:220px;
    object-fit:cover;
    transition:.4s;
}

.trek-card:hover img{
    transform:scale(1.08);
}

.difficulty{
    position:absolute;
    top:15px;
    right:15px;
    background:#2ecc71;
    color:#fff;
    padding:6px 14px;
    border-radius:20px;
    font-size:13px;
    font-weight:600;
}

.card-content{
    padding:20px;
}

.card-content h3{
    margin-bottom:10px;
    font-size:1.5rem;
}

.location{
    color:#6b7280;
    margin-bottom:18px;
}

.location i{
    color:#2ecc71;
    margin-right:5px;
}

.details{
    display:flex;
    justify-content:space-between;
    margin-bottom:20px;
    color:#555;
}

.details span{
    display:flex;
    align-items:center;
    gap:6px;
}

.bottom-row{
    display:flex;
    justify-content:space-between;
    align-items:center;
    margin-bottom:20px;
}

.rating{
    font-weight:600;
    font-size:16px;
}

.price{
    font-size:1.3rem;
    color:#2ecc71;
    font-weight:700;
}

.view-btn{
    width:100%;
    padding:13px;
    border:none;
    border-radius:10px;
    background:#2ecc71;
    color:#fff;
    font-size:15px;
    cursor:pointer;
    transition:.3s;
}

.view-btn:hover{
    background:#27ae60;
}

</style>