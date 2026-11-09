<template>

    <div class="dashboard">

        <h1 class="dashboard-title">
            Welcome Back 👋
        </h1>

        <p class="dashboard-subtitle">
            Ready for your next adventure?
        </p>


        <!-- Statistics -->

        <div class="stats">
            <div class="stat-card">
                <i class="bi bi-map"></i>
                <h2>{{ dashboard.upcoming_treks }}</h2>

                <p>Upcoming Treks</p>
            </div>


            <div class="stat-card">

                <i class="bi bi-calendar-check"></i>

                <h2>
                    {{ dashboard.total_bookings }}
                </h2>

                <p>
                    Total Bookings
                </p>

            </div>


            <div class="stat-card">

                <i class="bi bi-check-circle"></i>

                <h2>
                    {{ dashboard.completed }}
                </h2>

                <p>
                    Completed
                </p>

            </div>


            <div class="stat-card">

                <i class="bi bi-star-fill"></i>

                <h2>
                    {{ dashboard.favourite_difficulty }}
                </h2>

                <p>
                    Favourite Difficulty
                </p>

            </div>

        </div>


        <!-- Upcoming Treks -->

        <section class="upcoming-section">

            <div class="section-header">

                <h2>
                    Upcoming Treks
                </h2>

                <RouterLink to="/user/bookings">
                    View All
                </RouterLink>

            </div>


            <div
                v-if="dashboard.upcoming.length > 0"
                class="upcoming-container"
            >

                <DashBoardTrekCard
                    v-for="trek in dashboard.upcoming"
                    :key="trek.booking_id"
                    :trek="trek"
                />

            </div>


            <div
                v-else
                class="empty-message"
            >
                No upcoming treks. Start exploring!
            </div>

        </section>


        <!-- Recent Bookings -->

        <div class="history">

            <h2>
                Recent Bookings
            </h2>


            <table>

                <thead>

                    <tr>
                        <th>Trek</th>
                        <th>Location</th>
                        <th>Status</th>
                        <th>Date</th>
                    </tr>

                </thead>


                <tbody>

                    <tr
                        v-for="booking in dashboard.recent_bookings"
                        :key="booking.id"
                    >

                        <td>
                            {{ booking.trek_name }}
                        </td>

                        <td>
                            {{ booking.location }}
                        </td>

                        <td
                            :class="{
                                green: booking.status === 'BOOKED',
                                orange: booking.status === 'PENDING',
                                red: booking.status === 'CANCELLED',
                                blue: booking.status === 'COMPLETED'
                            }"
                        >
                            {{ booking.status }}
                        </td>

                        <td>
                            {{ booking.date }}
                        </td>

                    </tr>


                    <tr
                        v-if="dashboard.recent_bookings.length === 0"
                    >

                        <td
                            colspan="4"
                            class="empty-table"
                        >
                            No bookings yet.
                        </td>

                    </tr>

                </tbody>

            </table>

        </div>


        <!-- Recommended Treks -->

        <section class="recommend-section">

            <div class="section-header">

                <h2>
                    Recommended For You
                </h2>

                <RouterLink to="/user/browse">
                    Explore More
                </RouterLink>

            </div>

        </section>

    </div>

</template>

<script setup>

import { ref, onMounted } from 'vue'

import api from '@/services/api'

import DashBoardTrekCard from '@/components/DashBoardTrekCard.vue'


const dashboard = ref({

    upcoming_treks: 0,

    total_bookings: 0,

    completed: 0,

    favourite_difficulty: "None",

    upcoming: [],

    recent_bookings: []

})


const getDashboard = async () => {

    try {

        const response = await api.get(
            '/user/dashboard'
        )

        dashboard.value = response.data

        console.log(
            "Dashboard:",
            dashboard.value
        )

    } catch (error) {

        console.error(error)

        alert(
            error.response?.data?.message ||
            "Unable to load dashboard"
        )

    }

}


onMounted(() => {

    getDashboard()

})

</script>


<style scoped>
.dashboard {
    padding: 30px 40px;
    background: #f7f9f8;
    min-height: calc(100vh - 80px);
}

.dashboard-title {
    margin: 0;
    color: #26352c;
    font-size: 30px;
}

.dashboard-subtitle {
    margin-top: 8px;
    color: #777;
}


/* Statistics */

.stats {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
    margin: 30px 0;
}

.stat-card {
    background: white;
    padding: 25px;
    border-radius: 14px;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.06);
}

.stat-card i {
    font-size: 24px;
    color: #2f6b4f;
}

.stat-card h2 {
    margin: 15px 0 5px;
    font-size: 28px;
    color: #26352c;
}

.stat-card p {
    margin: 0;
    color: #777;
}


/* Section header */

.section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 18px;
}

.section-header h2 {
    margin: 0;
    color: #26352c;
}

.section-header a {
    color: #2f6b4f;
    text-decoration: none;
    font-weight: 600;
}

.section-header a:hover {
    text-decoration: underline;
}


/* Upcoming */

.upcoming-section {
    margin-top: 35px;
}

.upcoming-container {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}


/* Empty state */

.empty-message {
    background: white;
    padding: 35px;
    border-radius: 12px;
    text-align: center;
    color: #777;
}


/* History */

.history {
    background: white;
    margin-top: 35px;
    padding: 25px;
    border-radius: 14px;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.06);
}

.history h2 {
    margin-top: 0;
    color: #26352c;
}

.history table {
    width: 100%;
    border-collapse: collapse;
}

.history th,
.history td {
    padding: 15px;
    text-align: left;
    border-bottom: 1px solid #eee;
}

.history th {
    color: #555;
    font-size: 14px;
}

.history td {
    color: #666;
}

.green {
    color: #2f6b4f !important;
    font-weight: 600;
}

.orange {
    color: #e67e22 !important;
    font-weight: 600;
}

.red {
    color: #c0392b !important;
    font-weight: 600;
}

.blue {
    color: #2980b9 !important;
    font-weight: 600;
}

.empty-table {
    text-align: center !important;
    color: #888 !important;
}


/* Recommended */

.recommend-section {
    margin-top: 35px;
    padding-bottom: 40px;
}

.recommend-container {
    display: flex;
    gap: 20px;
}


/* Responsive */

@media (max-width: 1000px) {

    .stats {
        grid-template-columns: repeat(2, 1fr);
    }

    .upcoming-container {
        grid-template-columns: repeat(2, 1fr);
    }

}


@media (max-width: 650px) {

    .dashboard {
        padding: 20px;
    }

    .stats {
        grid-template-columns: 1fr;
    }

    .upcoming-container {
        grid-template-columns: 1fr;
    }

    .history {
        overflow-x: auto;
    }

    .history table {
        min-width: 600px;
    }

}
</style>