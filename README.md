## Trip API

### Features

- List all trips
- Filter trips by status using query parameters
- Update the status of a specific trip using a custom action

### Filter Trips

Returns trips filtered by their status.

**Endpoint**

```http
GET /trips/?status=<status>
```

**Example**

```http
GET /trips/?status=upcoming
```

### Update Trip Status

Updates only the `status` field of a specific trip.

**Endpoint**

```http
PATCH /trips/<id>/status/
```

**Request Body**

```json
{
    "status": "completed"
}
```

**Success Response**

```json
{
    "status": "completed"
}
```

**Valid Status Values**

- upcoming
- completed
- cancelled
