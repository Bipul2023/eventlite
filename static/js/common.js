$(document).ready(function () {

  // Update event
  $(".editEventBtn").on("click", function () {

    const id = $(this).data("id");
    const title = $(this).data("title");
    const desc = $(this).data("description");
    const starts = $(this).data("starts");

    $("#editEventTitle").val(title);
    $("#editEventDescription").val(desc);
    $("#editEventStartDate").val(starts);

    $("#editEventForm").attr("action", `/user_events/update/${id}/`);


  });

  //   Delete Event
  $(".deleteEventBtn").on("click", function () {
    const id = $(this).data("id");
    $("#deleteEventForm").attr("action", `/user_events/delete/${id}/`);

  });

  // Update Session
  $(".editSessionBtn").on("click", function () {

    const id = $(this).data("id");
    const title = $(this).data("title");
    const starts = $(this).data("starts");
    const ends = $(this).data("ends");
    const event_id = $(this).data("event-id");

    $("#editSessionTitle").val(title);
    $("#editSessionStartDate").val(starts);
    $("#editSessionEndDate").val(ends);

    $("#editSessionForm").attr("action", `/event/${event_id}/session/update/${id}/`);


  });

  //   Delete Session
  $(".deleteSessionBtn").on("click", function () {
    const id = $(this).data("id");
    const event_id = $(this).data("event-id");
    $("#deleteSessionForm").attr("action", `/event/${event_id}/session/delete/${id}/`);

  });

  // Bookmark
  $(".bookmarkToggleBtn").on("click", function () {
    const event_id = $(this).data("event-id");
    const bookmarkBtn = $(this);
    $.post({
      url: "/bookmark/",
      data: {
        event_id: event_id,
      },
      success: function (response, textStatus, xhr) {

        if (xhr.status === 200) {
          if (response.bookmarked) {
            alert("Bookmarked successfully!");
            $(bookmarkBtn).html("<i class='bi bi-star-fill'></i>");
            const bookmarkCount = $("#bookmarkCountId");
            const count = parseInt(bookmarkCount.data("bookmark-count"));
            bookmarkCount.data("bookmark-count", count + 1);
            bookmarkCount.text(count + 1);
          } else {
            alert("Bookmark removed!");
            $(bookmarkBtn).html("<i class='bi bi-star'></i>");
            const bookmarkCount = $("#bookmarkCountId");
            const count = parseInt(bookmarkCount.data("bookmark-count"));
            bookmarkCount.data("bookmark-count", count - 1);
            bookmarkCount.text(count - 1);
          }
        }
        else {
          alert("Something went wrong!" + " " + xhr.status + " " + response.error);
        }
      },
      error: function (xhr) {
        console.error(xhr.responseText);
        alert("Something went wrong!");
      }
    });

  });


  // Fetch comments
  function getCommentsByEvent(eventId) {
    $.get(`/comment/${eventId}/`, function (data) {
      const commentList = $("#commentList");
      commentList.empty();
      data.comments.forEach(comment => {
        commentList.append(`<li><strong>${comment.author}</strong>: ${comment.body}</li>`);
      });
    });
  }

  // Post comment
  $("#commentForm").on("submit", function (e) {
    e.preventDefault();
    const pathParts = window.location.pathname.split("/");
    const eventId = pathParts[pathParts.length - 2]; 
    const body = $("#commentText").val();
    if (!body) {
      alert("Comment should not be empty.");
      return;
    }
    $.post({
      url: `/comment/${eventId}/`,
      data: {
        body: body,
        
      },
      success: function (response, textStatus, xhr) {
        alert(response.message);
        if (xhr.status === 201) {
          $("#commentText").val("");
          
          const newComment = `
        <div class="card mb-3 shadow-sm">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center mb-2">
              <h6 class="mb-0 fw-bold">${response.comment.author}</h6>
              <small class="text-muted">${response.comment.created_at}</small>
            </div>
            <p class="mb-0">${response.comment.body}</p>
          </div>
        </div>
      `;
      $("#commentsList").prepend(newComment);
      const commentsCount = $("#commentsCount");
      const count = parseInt(commentsCount.data("count"));
      commentsCount.data("count", count + 1);
      commentsCount.text(`Comments (${count + 1})`);
        }
      },
      error: function (xhr) {
        alert(xhr.responseJSON?.error || "Error adding comment.");
      }
    });
  });

});