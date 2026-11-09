<template>

    <div class="trek-details-page">

        <div v-if="trek.id" class="trek-details-card">

            <div class="trek-image-section">

                <img
                    src="../../assets/images/070620-014-The-Tetons.jpg"
                >

            </div>

            <div class="trek-info">

                <p class="location">
                    <i class="bi bi-geo-alt-fill"></i>
                    {{ trek.location }}
                </p>

                <h1>{{ trek.name }}</h1>

                <p class="description">
                    {{ trek.description }}
                </p>

                <div class="details-grid">

                    <div class="detail-item">
                        <i class="bi bi-bar-chart-fill"></i>
                        <div>
                            <span>Difficulty</span>
                            <strong>{{ trek.difficulty }}</strong>
                        </div>
                    </div>

                    <div class="detail-item">
                        <i class="bi bi-calendar3"></i>
                        <div>
                            <span>Duration</span>
                            <strong>{{ trek.duration }} Days</strong>
                        </div>
                    </div>

                    <div class="detail-item">
                        <i class="bi bi-people-fill"></i>
                        <div>
                            <span>Available Slots</span>
                            <strong>{{ trek.available_slots }}</strong>
                        </div>
                    </div>

                    <div class="detail-item">
                        <i class="bi bi-calendar-check"></i>
                        <div>
                            <span>Dates</span>
                            <strong>
                                {{ trek.start_date }} → {{ trek.end_date }}
                            </strong>
                        </div>
                    </div>

                </div>

                <div class="booking-section">

                    <div class="price">
                        <span>Price</span>
                        <strong>₹{{ trek.price }}</strong>
                    </div>
                    <div class="participants">

                    <label>Participants</label>

                    <input
                        type="number"
                        v-model.number="participants"
                        min="1"
                        :max="trek.available_slots"
                    >

                    </div>
                    <button
                        class="book-btn"
                        @click="bookTrek"
                    >
                        Book Trek
                    </button>

                </div>

            </div>

        </div>

        <div v-else class="loading">
            Loading trek details...
        </div>

    </div>

</template>


<script setup>

import { ref, onMounted } from 'vue'
import { useRoute, useRouter} from 'vue-router'
import api from '@/services/api'

const route = useRoute()
const router=useRouter()

const trek = ref({})
const participants = ref(1)

const getTrek = async () => {

    try {

        const response = await api.get(
            `/user/treks/${route.params.trekId}`
        )

        trek.value = response.data

    } catch (error) {

        console.error(error)

        alert(
            error.response?.data?.message ||
            "Unable to load trek"
        )
    }
}


const bookTrek = async () => {

if (participants.value < 1) {
    alert("At least 1 participant is required")
    return
}

if (participants.value > trek.value.available_slots) {
    alert("Not enough available slots")
    return
}

try {

    const response = await api.post('/user/bookings', {
        trek_id: trek.value.id,
        participants: participants.value
    })

    alert(
        response.data.message ||
        "Trek booked successfully"
    )
    router.push('/user/bookings')

    router.push('/user/bookings')

} catch (error) {

    console.error(error)

    alert(
        error.response?.data?.message ||
        "Booking failed"
    )
    
}
}

onMounted(() => {

    getTrek()

})

</script>

<style scoped>

.trek-details-page {
    padding: 40px;
    min-height: calc(100vh - 80px);
    background: #f7f9f8;
}

.trek-details-card {
    max-width: 1100px;
    margin: 0 auto;
    background: white;
    border-radius: 18px;
    overflow: hidden;
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.08);
}

.trek-image-section {
    width: 100%;
    height: 380px;
    overflow: hidden;
}

.trek-image-section img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.trek-info {
    padding: 35px;
}

.location {
    color: #2f6b4f;
    font-size: 15px;
    font-weight: 600;
    margin-bottom: 10px;
}

.location i {
    margin-right: 6px;
}

.trek-info h1 {
    font-size: 36px;
    margin: 5px 0 15px;
    color: #24352b;
}

.description {
    color: #666;
    line-height: 1.7;
    font-size: 16px;
    margin-bottom: 30px;
}

.details-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 18px;
    margin-bottom: 30px;
}

.detail-item {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 18px;
    background: #f5f8f6;
    border-radius: 12px;
}

.detail-item > i {
    font-size: 22px;
    color: #2f6b4f;
}

.detail-item div {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.detail-item span {
    font-size: 13px;
    color: #777;
}

.detail-item strong {
    font-size: 15px;
    color: #26352c;
}

.booking-section {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-top: 25px;
    border-top: 1px solid #eee;
}

.price {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.price span {
    font-size: 13px;
    color: #777;
}

.price strong {
    font-size: 28px;
    color: #2f6b4f;
}

.book-btn {
    padding: 13px 30px;
    border: none;
    border-radius: 8px;
    background: #2f6b4f;
    color: white;
    font-size: 16px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.3s ease;
}

.book-btn:hover {
    background: #24543e;
    transform: translateY(-2px);
}

.loading {
    text-align: center;
    padding: 80px;
    font-size: 18px;
    color: #666;
}


@media (max-width: 768px) {

    .trek-details-page {
        padding: 20px;
    }

    .trek-image-section {
        height: 250px;
    }

    .trek-info {
        padding: 25px;
    }

    .trek-info h1 {
        font-size: 28px;
    }

    .details-grid {
        grid-template-columns: 1fr;
    }

    .booking-section {
        flex-direction: column;
        align-items: flex-start;
        gap: 20px;
    }

    .book-btn {
        width: 100%;
    }

}

</style>