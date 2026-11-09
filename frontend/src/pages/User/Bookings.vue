<template>

    <div class="bookings-page">
    
        <div class="page-header">
    
            <div>
                <h1>My Bookings</h1>
                <p>Manage your upcoming trekking adventures.</p>
            </div>
    
            <RouterLink to="/user/browse" class="browse-btn">
                Browse More Treks
            </RouterLink>
    
        </div>
    
        <div class="booking-list">
            <BookingCard
            v-for="booking in bookings"
            :key="booking.id"
            :booking="booking"
            />
        </div>
    
    </div>
    
</template>
    
<script setup>
import BookingCard from '@/components/BookingCard.vue';
import { ref, onMounted} from 'vue'
import api from '@/services/api'
const bookings=ref([])

const getBookings = async () => {

    try {
        const response = await api.get('/user/bookings')
        bookings.value = response.data
        console.log("Bookings:", bookings.value)

    } catch (error) {

        console.error(error)
        alert(
            error.response?.data?.message ||
            "Unable to load bookings"
        )
    }
}

onMounted(() => {
getBookings()
})

    
</script>
    
 <style scoped>
    
    .bookings-page{
        min-height:100vh;
        background:#f4f6f9;
        padding:35px;
    }
    
    .page-header{
        display:flex;
        justify-content:space-between;
        align-items:center;
        margin-bottom:35px;
    }
    
    .page-header h1{
        font-size:2rem;
        margin-bottom:8px;
        color:#1f2937;
    }
    
    .page-header p{
        color:#6b7280;
    }
    
    .browse-btn{
        border:none;
        background:#2ecc71;
        color:#fff;
        padding:12px 22px;
        border-radius:10px;
        cursor:pointer;
        font-size:15px;
        transition:.3s;
        text-decoration: none;
    }
    
    .browse-btn:hover{
        background:#27ae60;
    }
    
    .booking-list{
        display:flex;
        flex-direction:column;
        gap:25px;
    }
    
    @media(max-width:900px){
    
        .page-header{
            flex-direction:column;
            align-items:flex-start;
            gap:20px;
        }
    
    }
    </style>