import React, { useState, useEffect } from 'react';
import axios from 'axios';
import 'bootstrap/dist/css/bootstrap.min.css';

function App() {
  const [records, setRecords] = useState([]);
  const [count, setCount] = useState(0);
  const [page, setPage] = useState(1);
  const pageSize = 10;

  const [column, setColumn] = useState('name');
  const [condition, setCondition] = useState('contains');
  const [filterValue, setFilterValue] = useState('');
  const [validationError, setValidationError] = useState('');

  const [sortBy, setSortBy] = useState('');
  const [order, setOrder] = useState('asc');

  const getAvailableConditions = (col) => {
    if (col === 'name') {
      return [
        { value: 'contains', label: 'Содержит' },
        { value: 'equals', label: 'Равно' },
      ];
    }
    return [
      { value: 'equals', label: 'Равно' },
      { value: 'gt', label: 'Больше' },
      { value: 'lt', label: 'Меньше' },
    ];
  };

  const validateInput = (col, val) => {
    if (!val.trim()) return '';
    if (col === 'quantity' && !/^-?\d+$/.test(val.trim())) {
      return 'Количество должно быть целым числом.';
    }
    if (col === 'distance' && isNaN(Number(val.trim()))) {
      return 'Расстояние должно быть числом.';
    }
    if (col === 'date' && !/^\d{4}-\d{2}-\d{2}$/.test(val.trim())) {
      return 'Дата должна быть в формате ГГГГ-ММ-ДД.';
    }
    return '';
  };

  const fetchRecords = async () => {
    const errorMsg = validateInput(column, filterValue);
    setValidationError(errorMsg);
    if (errorMsg) return;

    try {
      const params = { page };
      if (filterValue.trim() !== '') {
        params.column = column;
        params.condition = condition;
        params.value = filterValue.trim();
      }
      if (sortBy) {
        params.sort_by = sortBy;
        params.order = order;
      }

      const response = await axios.get('/api/records/', { params });
      setRecords(response.data.results);
      setCount(response.data.count);
    } catch (err) {
      if (err.response && err.response.data) {
        setValidationError(JSON.stringify(err.response.data));
      }
    }
  };

  useEffect(() => {
    fetchRecords();
  }, [page, column, condition, filterValue, sortBy, order]);

  const handleColumnChange = (e) => {
    const newCol = e.target.value;
    setColumn(newCol);
    setFilterValue('');
    setValidationError('');
    setPage(1);
    const available = getAvailableConditions(newCol);
    setCondition(available[0].value);
  };

  const handleSort = (field) => {
    if (sortBy === field) {
      setOrder(order === 'asc' ? 'desc' : 'asc');
    } else {
      setSortBy(field);
      setOrder('asc');
    }
    setPage(1);
  };

  const renderSortIcon = (field) => {
    if (sortBy !== field) return ' ↕';
    return order === 'asc' ? ' ↑' : ' ↓';
  };

  const totalPages = Math.ceil(count / pageSize);

  return (
    <div className="container mt-5">
      <h2 className="mb-4">Таблица маршрутов</h2>

      <div className="row g-3 mb-4">
        <div className="col-md-3">
          <label className="form-label">Колонка</label>
          <select className="form-select" value={column} onChange={handleColumnChange}>
            <option value="name">Название</option>
            <option value="date">Дата</option>
            <option value="quantity">Количество</option>
            <option value="distance">Расстояние</option>
          </select>
        </div>

        <div className="col-md-3">
          <label className="form-label">Условие</label>
          <select
            className="form-select"
            value={condition}
            onChange={(e) => {
              setCondition(e.target.value);
              setPage(1);
            }}
          >
            {getAvailableConditions(column).map((cond) => (
              <option key={cond.value} value={cond.value}>
                {cond.label}
              </option>
            ))}
          </select>
        </div>

        <div className="col-md-4">
          <label className="form-label">Значение</label>
          <input
            type="text"
            className={`form-control ${validationError ? 'is-invalid' : ''}`}
            placeholder={column === 'date' ? 'ГГГГ-ММ-ДД' : 'Введите значение...'}
            value={filterValue}
            onChange={(e) => {
              setFilterValue(e.target.value);
              setPage(1);
            }}
          />
          {validationError && <div className="invalid-feedback">{validationError}</div>}
        </div>

        <div className="col-md-2 d-flex align-items-end">
          <button
            className="btn btn-outline-secondary w-100"
            onClick={() => {
              setFilterValue('');
              setSortBy('');
              setPage(1);
              setValidationError('');
            }}
          >
            Сбросить
          </button>
        </div>
      </div>

      <div className="table-responsive">
        <table className="table table-bordered table-hover">
          <thead className="table-light">
            <tr>
              <th>Дата</th>
              <th style={{ cursor: 'pointer' }} onClick={() => handleSort('name')}>
                Название{renderSortIcon('name')}
              </th>
              <th style={{ cursor: 'pointer' }} onClick={() => handleSort('quantity')}>
                Количество{renderSortIcon('quantity')}
              </th>
              <th style={{ cursor: 'pointer' }} onClick={() => handleSort('distance')}>
                Расстояние{renderSortIcon('distance')}
              </th>
            </tr>
          </thead>
          <tbody>
            {records.length > 0 ? (
              records.map((item) => (
                <tr key={item.id}>
                  <td>{item.date}</td>
                  <td>{item.name}</td>
                  <td>{item.quantity}</td>
                  <td>{item.distance}</td>
                </tr>
              ))
            ) : (
              <tr>
                <td colSpan="4" className="text-center text-muted">
                  Данные не найдены
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>

      {totalPages > 1 && (
        <nav>
          <ul className="pagination justify-content-center">
            <li className={`page-item ${page === 1 ? 'disabled' : ''}`}>
              <button className="page-link" onClick={() => setPage(page - 1)}>
                Назад
              </button>
            </li>
            {Array.from({ length: totalPages }, (_, idx) => idx + 1).map((pageNum) => (
              <li key={pageNum} className={`page-item ${page === pageNum ? 'active' : ''}`}>
                <button className="page-link" onClick={() => setPage(pageNum)}>
                  {pageNum}
                </button>
              </li>
            ))}
            <li className={`page-item ${page === totalPages ? 'disabled' : ''}`}>
              <button className="page-link" onClick={() => setPage(page + 1)}>
                Вперед
              </button>
            </li>
          </ul>
        </nav>
      )}
    </div>
  );
}

export default App;
