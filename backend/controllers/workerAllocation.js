// Pseudo-implementation for area allocation
module.exports.allocateAreas = async (workers, households) => {
  // This function should implement VRP (e.g. via Google OR-Tools or Directions API)
  // For now, assign n households per worker
  let assignments = [];
  let i = 0;
  households.forEach(house => {
    assignments.push({ worker: workers[i % workers.length]._id, houseId: house._id });
    i++;
  });
  return assignments;
}