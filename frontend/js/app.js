
/* ==========================================
   INSUREMATE - FRONTEND APPLICATION
========================================== */

// API configuration
const API_URL = "/chat/";

// Current conversation session
let currentSessionId = null;
let isProcessing = false;


// DOM elements
const messageInput = document.getElementById("message-input");
const sendButton = document.getElementById("send-btn");
const chatMessages = document.getElementById("chat-messages");
const welcomeScreen = document.getElementById("welcome-screen");
const activityContent = document.getElementById("activity-content");
const newChatButton = document.getElementById("new-chat-btn");
const conversationList = document.getElementById("conversation-list");


// ==========================================
// 1. SEND MESSAGE
// ==========================================

async function sendMessage(message) {

    message = message.trim();

    if (!message || isProcessing) {
        return;
    }

    // Hide welcome screen after first message
    welcomeScreen.classList.add("hidden");

    // Display user's message
    addMessage(message, "user");

    // Clear input
    messageInput.value = "";

    // Show loading state
    setLoadingState(true);
    showTypingIndicator();

    try {

        // Prepare API request
        const requestBody = {
            message: message
        };

        // Reuse existing session if available
        if (currentSessionId) {
            requestBody.session_id = currentSessionId;
        }

        // Call FastAPI
        const response = await fetch(API_URL, {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(requestBody)
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const result = await response.json();

        if (!result.success) {
            throw new Error("Unable to process your message.");
        }

        // Store session ID returned by backend
        currentSessionId = result.session_id;

        // Display assistant response
        addMessage(result.data.response, "assistant");

        // Display tool execution history
        displayToolActivity(
            result.data.tool_execution_history
        );

        // Update conversation sidebar
        updateConversationList();

    } catch (error) {

        console.error("Chat error:", error);

        addMessage(
            "Sorry, something went wrong while processing your request. Please try again.",
            "assistant"
        );

        displayErrorActivity(error.message);

    } finally {

        removeTypingIndicator();
        setLoadingState(false);

    }
}


// ==========================================
// 2. ADD MESSAGE TO CHAT
// ==========================================



function addMessage(message, sender) {

    const messageWrapper = document.createElement("div");

    // These classes control the message alignment.
    messageWrapper.classList.add("message-row", sender);

    const messageBubble = document.createElement("div");

    // These classes control the bubble appearance.
    messageBubble.classList.add("message-bubble");

    if (sender === "user") {

        messageBubble.classList.add("user-message");
        messageBubble.textContent = message;

    } else {

        messageBubble.classList.add("assistant-message");

        const formattedMessage = marked.parse(message);

        messageBubble.innerHTML = DOMPurify.sanitize(
            formattedMessage
        );
    }

    messageWrapper.appendChild(messageBubble);
    chatMessages.appendChild(messageWrapper);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}




// ==========================================
// 3. LOADING STATE
// ==========================================

function setLoadingState(loading) {

    isProcessing = loading;

    sendButton.disabled = loading;
    messageInput.disabled = loading;

    sendButton.textContent = loading ? "Thinking..." : "Send";

    sendButton.classList.toggle("opacity-50", loading);
    sendButton.classList.toggle("cursor-not-allowed", loading);
}


// ==========================================
// 4. DISPLAY TOOL EXECUTION HISTORY
// ==========================================

function displayToolActivity(toolHistory) {

    activityContent.innerHTML = "";

    if (!toolHistory || toolHistory.length === 0) {

        activityContent.innerHTML = `
            <p class="text-sm text-gray-500 text-center mt-10">
                No tools were executed for this message.
            </p>
        `;

        return;
    }

    toolHistory.forEach((tool, index) => {

        const toolCard = document.createElement("div");

        toolCard.className =
            "bg-surface-700 rounded-lg p-4 mb-3 border border-gray-700";

        const heading = document.createElement("div");

        heading.className =
            "flex items-center justify-between gap-2 mb-3";

        const toolName = document.createElement("span");

        toolName.className =
            "text-sm font-semibold text-brand-400 break-all";

        toolName.textContent = tool.tool;

        const status = document.createElement("span");

        status.className = "text-xs text-green-400 shrink-0";
        status.textContent = "Executed";

        heading.appendChild(toolName);
        heading.appendChild(status);

        const details = document.createElement("details");

        details.className = "text-xs text-gray-400";

        const summary = document.createElement("summary");

        summary.className =
            "cursor-pointer hover:text-white transition";

        summary.textContent = "View execution details";

        const executionDetails = document.createElement("pre");

        executionDetails.className =
            "mt-3 p-3 bg-surface-900 rounded-lg overflow-x-auto whitespace-pre-wrap break-all";

        executionDetails.textContent =
            JSON.stringify({
                arguments: tool.arguments,
                result: tool.result
            }, null, 2);

        details.appendChild(summary);
        details.appendChild(executionDetails);

        toolCard.appendChild(heading);
        toolCard.appendChild(details);

        activityContent.appendChild(toolCard);

    });

}


// ==========================================
// 5. DISPLAY ERROR IN ACTIVITY PANEL
// ==========================================

function displayErrorActivity(errorMessage) {

    activityContent.innerHTML = "";

    const errorElement = document.createElement("p");

    errorElement.className =
        "text-sm text-red-400 bg-red-500/10 p-3 rounded-lg";

    errorElement.textContent = errorMessage;

    activityContent.appendChild(errorElement);

}


// ==========================================
// 6. START NEW CONVERSATION
// ==========================================

function startNewConversation() {

    currentSessionId = null;

    // Remove existing chat messages
    chatMessages.querySelectorAll(".message-wrapper-placeholder").forEach(
        element => element.remove()
    );

    // Remove all message bubbles
    const messages = chatMessages.querySelectorAll(
        ".message-bubble"
    );

    messages.forEach(message => {
        message.parentElement.remove();
    });

    // Show welcome screen
    welcomeScreen.classList.remove("hidden");

    // Reset activity panel
    activityContent.innerHTML = `
        <div class="text-center text-gray-500 mt-20">

            <div class="text-3xl mb-3">⚙</div>

            <p class="text-sm">No activity yet</p>

            <p class="text-xs mt-2">
                Tool executions will appear here.
            </p>

        </div>
    `;

    messageInput.value = "";

}


// ==========================================
// 7. UPDATE CONVERSATION SIDEBAR
// ==========================================

function updateConversationList() {

    conversationList.innerHTML = "";

    const conversationItem = document.createElement("div");

    conversationItem.className =
        "bg-surface-700 rounded-lg px-3 py-3 text-sm text-gray-300";

    conversationItem.textContent = "Current conversation";

    conversationList.appendChild(conversationItem);

}


// ==========================================
// 8. EVENT LISTENERS
// ==========================================


// Send button
sendButton.addEventListener("click", () => {

    sendMessage(messageInput.value);

});


// Enter to send, Shift + Enter for a new line
messageInput.addEventListener("keydown", event => {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();

        sendMessage(messageInput.value);

    }

});


// New conversation button
newChatButton.addEventListener("click", () => {

    startNewConversation();

});


// Suggested question buttons
document.querySelectorAll(
    ".suggestion-btn, .sample-prompt"
).forEach(button => {

    button.addEventListener("click", () => {

        const message = button.dataset.message;

        sendMessage(message);

    });

});


function showTypingIndicator() {

    const typingRow = document.createElement("div");

    typingRow.id = "typing-indicator";
    typingRow.className = "message-row assistant";

    typingRow.innerHTML = `
        <div class="typing-bubble">
            <span></span>
            <span></span>
            <span></span>
            <small>InsureMate is thinking...</small>
        </div>
    `;

    chatMessages.appendChild(typingRow);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


function removeTypingIndicator() {

    const indicator = document.getElementById(
        "typing-indicator"
    );

    if (indicator) {
        indicator.remove();
    }
}
