
<template>
    <div class="history-page">
        <header class="page-header">
            <div>
                <span class="eyebrow">YOUR JOURNEY</span>
                <h1>Trek History</h1>
                <p>Every adventure, milestone and memory in one place.</p>
            </div>

            <div class="header-actions">
                <button
                    type="button"
                    class="export-btn"
                    :disabled="exporting"
                    @click="requestBookingHistoryExport"
                >
                    <i
                        :class="exporting
                            ? 'bi bi-arrow-repeat'
                            : 'bi bi-file-earmark-spreadsheet'"
                    ></i>
                    {{ exporting ? 'Requesting...' : 'Export Booking History' }}
                </button>

                <RouterLink to="/user/browse" class="browse-btn">
                    <i class="bi bi-compass"></i>
                    Explore Treks
                </RouterLink>
            </div>
        </header>

        <!-- Export notification -->
        <div
            v-if="exportMessage"
            class="export-message"
            :class="exportMessageType"
            role="status"
            aria-live="polite"
        >
            <i
                :class="exportMessageType === 'success'
                    ? 'bi bi-check-circle-fill'
                    : 'bi bi-exclamation-circle-fill'"
            ></i>
            <span>{{ exportMessage }}</span>
        </div>

        <!-- Summary -->
        <section class="history-stats">
            <article class="stat-card">
                <span class="stat-icon completed-icon">
                    <i class="bi bi-check-circle"></i>
                </span>
                <div>
                    <h2>{{ summary.completed }}</h2>
                    <p>Completed</p>
                </div>
            </article>

            <article class="stat-card">
                <span class="stat-icon ongoing-icon">
                    <i class="bi bi-signpost-split"></i>
                </span>
                <div>
                    <h2>{{ summary.ongoing }}</h2>
                    <p>Ongoing</p>
                </div>
            </article>

            <article class="stat-card">
                <span class="stat-icon upcoming-icon">
                    <i class="bi bi-calendar-event"></i>
                </span>
                <div>
                    <h2>{{ summary.upcoming }}</h2>
                    <p>Upcoming</p>
                </div>
            </article>

            <article class="stat-card">
                <span class="stat-icon cancelled-icon">
                    <i class="bi bi-x-circle"></i>
                </span>
                <div>
                    <h2>{{ summary.cancelled }}</h2>
                    <p>Cancelled</p>
                </div>
            </article>
        </section>

        <!-- History -->
        <section class="history-section">
            <div class="history-toolbar">
                <div>
                    <h2>Your Adventures</h2>
                    <p>Review your bookings and trek progress.</p>
                </div>

                <div class="history-search">
                    <i class="bi bi-search"></i>
                    <input
                        v-model="searchTerm"
                        type="search"
                        placeholder="Search trek or location..."
                    >
                </div>
            </div>

            <!-- Filters -->
            <div class="history-filters">
                <button
                    v-for="filter in filters"
                    :key="filter.value"
                    type="button"
                    :class="{ active: selectedStatus === filter.value }"
                    @click="selectedStatus = filter.value"
                >
                    {{ filter.label }}
                </button>
            </div>

            <div v-if="loading" class="history-message">
                <i class="bi bi-arrow-repeat"></i>
                Loading your trek history...
            </div>

            <div v-else-if="errorMessage" class="history-message error">
                {{ errorMessage }}
                <button type="button" @click="getHistory">
                    Try Again
                </button>
            </div>

            <div v-else-if="filteredTreks.length" class="history-list">
                <HistoryTrekCard
                    v-for="trek in filteredTreks"
                    :key="trek.booking_id"
                    :trek="trek"
                />
            </div>

            <div v-else class="history-empty">
                <i class="bi bi-backpack"></i>
                <h3>No treks found</h3>
                <p>
                    {{ searchTerm
                        ? 'Try a different search.'
                        : 'There are no bookings in this category yet.' }}
                </p>
                <RouterLink to="/user/browse" class="browse-btn">
                    Find Your Next Trek
                </RouterLink>
            </div>
        </section>
    </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '@/services/api'
import HistoryTrekCard from '@/components/HistoryTrekCard.vue'

const loading = ref(true)
const errorMessage = ref('')
const searchTerm = ref('')
const selectedStatus = ref('ALL')
const treks = ref([])

const summary = ref({
    completed: 0,
    ongoing: 0,
    upcoming: 0,
    cancelled: 0
})

// Export booking history state
const exporting = ref(false)
const exportMessage = ref('')
const exportMessageType = ref('success')

const filters = [
    { label: 'All Treks', value: 'ALL' },
    { label: 'Completed', value: 'COMPLETED' },
    { label: 'Ongoing', value: 'ONGOING' },
    { label: 'Upcoming', value: 'UPCOMING' },
    { label: 'Cancelled', value: 'CANCELLED' }
]

const filteredTreks = computed(() => {
    const search = searchTerm.value.trim().toLowerCase()

    return treks.value.filter((trek) => {
        const matchesStatus =
            selectedStatus.value === 'ALL' ||
            trek.history_status === selectedStatus.value

        const matchesSearch =
            !search ||
            trek.trek_name.toLowerCase().includes(search) ||
            trek.location.toLowerCase().includes(search)

        return matchesStatus && matchesSearch
    })
})

// Fetch user's trekking history
const getHistory = async () => {
    loading.value = true
    errorMessage.value = ''

    try {
        const response = await api.get('/user/history')

        treks.value = response.data.treks || []

        summary.value = response.data.summary || {
            completed: 0,
            ongoing: 0,
            upcoming: 0,
            cancelled: 0
        }

        console.log('History data:', response.data)
    } catch (error) {
        console.log('Error fetching history:', error)

        errorMessage.value =
            error.response?.data?.message ||
            'Unable to load trek history. Please try again later.'
    } finally {
        loading.value = false
    }
}

// Request asynchronous booking history export
const requestBookingHistoryExport = async () => {
    if (exporting.value) return

    exporting.value = true
    exportMessage.value = ''

    try {
        const response = await api.post('/user/export-history')

        exportMessage.value =
            response.data?.message ||
            'Your booking history export has been queued. You will receive the CSV through email.'

        exportMessageType.value = 'success'
    } catch (error) {
        console.error('Booking history export error:', error)

        exportMessage.value =
            error.response?.data?.message ||
            'Unable to request the booking history export. Please try again.'

        exportMessageType.value = 'error'
    } finally {
        exporting.value = false
    }
}

onMounted(() => {
    getHistory()
})
</script>

<style scoped>
.history-page {
    min-height: 100vh;
    padding: 35px;
    background: #f4f6f9;
    color: #1f2937;
}

.page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    margin-bottom: 30px;
}

.eyebrow {
    color: #27845b;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.page-header h1 {
    margin: 7px 0;
    font-size: 32px;
}

.page-header p,
.history-toolbar p {
    margin: 0;
    color: #6b7280;
}

.header-actions {
    display: flex;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
}

.browse-btn,
.export-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 12px 18px;
    border-radius: 9px;
    font-weight: 600;
    text-decoration: none;
    cursor: pointer;
    transition: all 0.2s ease;
}

.browse-btn {
    border: none;
    background: #27845b;
    color: white;
}

.browse-btn:hover {
    background: #1d6846;
    color: white;
}

.export-btn {
    border: 1px solid #27845b;
    background: white;
    color: #27845b;
}

.export-btn:hover:not(:disabled) {
    background: #ecfdf5;
}

.export-btn:disabled {
    opacity: 0.65;
    cursor: not-allowed;
}

.export-message {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 13px 16px;
    margin-bottom: 22px;
    border-radius: 9px;
    font-size: 14px;
    line-height: 1.5;
}

.export-message.success {
    background: #ecfdf5;
    border: 1px solid #bbf7d0;
    color: #166534;
}

.export-message.error {
    background: #fef2f2;
    border: 1px solid #fecaca;
    color: #b91c1c;
}

.export-message i {
    margin-top: 2px;
}

.history-stats {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 18px;
    margin-bottom: 35px;
}

.stat-card {
    display: flex;
    align-items: center;
    gap: 15px;
    padding: 22px;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    background: white;
}

.stat-icon {
    display: grid;
    place-items: center;
    flex-shrink: 0;
    width: 46px;
    height: 46px;
    border-radius: 12px;
    font-size: 21px;
}

.completed-icon {
    background: #dcfce7;
    color: #15803d;
}

.ongoing-icon {
    background: #dbeafe;
    color: #1d4ed8;
}

.upcoming-icon {
    background: #fef3c7;
    color: #92400e;
}

.cancelled-icon {
    background: #fee2e2;
    color: #b91c1c;
}

.stat-card h2 {
    margin: 0;
    font-size: 25px;
}

.stat-card p {
    margin: 4px 0 0;
    color: #6b7280;
    font-size: 13px;
}

.history-section {
    padding: 25px;
    border: 1px solid #e5e7eb;
    border-radius: 16px;
    background: white;
}

.history-toolbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    flex-wrap: wrap;
}

.history-toolbar h2 {
    margin: 0 0 6px;
    font-size: 22px;
}

.history-toolbar p {
    font-size: 14px;
}

.history-search {
    display: flex;
    align-items: center;
    gap: 10px;
    width: min(100%, 310px);
    padding: 11px 14px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    color: #6b7280;
}

.history-search input {
    width: 100%;
    min-width: 0;
    border: none;
    outline: none;
    background: transparent;
    color: #1f2937;
}

.history-filters {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin: 25px 0;
}

.history-filters button {
    padding: 9px 15px;
    border: 1px solid #e5e7eb;
    border-radius: 20px;
    background: white;
    color: #4b5563;
    cursor: pointer;
    font-size: 13px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.history-filters button:hover {
    border-color: #27845b;
    color: #27845b;
}

.history-filters button.active {
    border-color: #27845b;
    background: #27845b;
    color: white;
}

.history-list {
    display: flex;
    flex-direction: column;
    gap: 20px;
}

.history-message,
.history-empty {
    padding: 45px 15px;
    text-align: center;
    color: #6b7280;
}

.history-message > i,
.history-empty > i {
    display: block;
    margin-bottom: 12px;
    font-size: 35px;
    color: #27845b;
}

.history-message.error {
    color: #b91c1c;
}

.history-message button {
    display: block;
    margin: 12px auto 0;
    padding: 9px 15px;
    border: none;
    border-radius: 8px;
    background: #27845b;
    color: white;
    cursor: pointer;
}

.history-empty h3 {
    margin: 0 0 8px;
    color: #1f2937;
}

.history-empty p {
    margin: 0 0 20px;
}

@media (max-width: 1000px) {
    .history-stats {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 650px) {
    .history-page {
        padding: 20px 14px;
    }

    .page-header {
        align-items: flex-start;
        flex-direction: column;
    }

    .page-header h1 {
        font-size: 27px;
    }

    .header-actions {
        width: 100%;
    }

    .header-actions .browse-btn,
    .header-actions .export-btn {
        flex: 1;
    }

    .history-section {
        padding: 16px;
    }

    .history-stats {
        gap: 10px;
    }

    .stat-card {
        gap: 10px;
        padding: 14px 10px;
    }

    .stat-icon {
        width: 38px;
        height: 38px;
        font-size: 18px;
    }

    .stat-card h2 {
        font-size: 21px;
    }

    .history-toolbar {
        align-items: stretch;
    }

    .history-search {
        width: auto;
    }
}
</style>
