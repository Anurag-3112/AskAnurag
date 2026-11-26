import axios from "axios";

const api = axios.create({
    baseURL:
        import.meta.env.VITE_API_URL ||
        "http://localhost:8000/api/v1",
    timeout: 90000,
    headers: {
        "Content-Type": "application/json",
    },
});

let controller = null;

export const cancelPendingRequest = () => {
    if (controller) {
        controller.abort();
        controller = null;
    }
};

export const sendMessage = async (
    message,
    developerMode = false
) => {
    try {
        // Cancel previous request if still running
        if (controller) {
            controller.abort();
        }

        controller = new AbortController();

        const response = await api.post(
            "/chat",
            {
                message,
                developer_mode: developerMode,
            },
            {
                signal: controller.signal,
            }
        );

        controller = null;

        return response.data;

    } catch (error) {

        controller = null;

        // Ignore cancelled requests
        if (
            error.name === "CanceledError" ||
            error.code === "ERR_CANCELED"
        ) {
            return null;
        }

        if (error.response) {
            throw new Error(
                error.response.data.detail ||
                "Server error."
            );
        }

        if (error.code === "ECONNABORTED") {
            throw new Error(
                "Request timed out. The backend is still warming up or took too long—please try again."
            );
        }

        if (error.request) {
            throw new Error(
                "Unable to reach the backend."
            );
        }

        throw new Error(
            error.message ||
            "Unexpected error."
        );
    }
};

export default api;