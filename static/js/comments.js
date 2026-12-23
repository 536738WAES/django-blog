const editButtons = document.getElementsByClassName("btn-edit");
const deleteButtons = document.getElementsByClassName("btn-delete");
const commentText = document.getElementById("id_body");
const commentForm = document.getElementById("commentForm");
const submitButton = document.getElementById("submitButton");
const deleteConfirm = document.getElementById("deleteConfirm");
const deleteModal = new bootstrap.Modal(document.getElementById("deleteModal"));

// Edit: copy the comment into the form, and point the form at the edit address.
for (let button of editButtons) {
    button.addEventListener("click", (e) => {
        let commentId = e.target.getAttribute("data-comment-id");
        commentText.value = document.getElementById(`comment${commentId}`).innerText;
        submitButton.innerText = "Update";
        commentForm.setAttribute("action", `edit_comment/${commentId}/`);
        commentText.focus();
    });
}

// Delete: open the "are you sure?" box and remember which comment it is.
let commentToDelete = null;

for (let button of deleteButtons) {
    button.addEventListener("click", (e) => {
        commentToDelete = e.target.getAttribute("data-comment-id");
        deleteModal.show();
    });
}

// Only delete once they confirm. This sends a POST, with the security token.
deleteConfirm.addEventListener("click", (e) => {
    e.preventDefault();
    commentForm.setAttribute("action", `delete_comment/${commentToDelete}/`);
    commentForm.submit();
});
